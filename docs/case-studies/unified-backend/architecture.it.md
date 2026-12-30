---
title: "Unified Backend Platform | Architettura"
description: "Framework backend di Delis in Vemar: modelli comuni dei dispositivi, prove di compatibilità, aggiornamenti a eventi e confini dell’architettura di riferimento."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Architettura unified backend plugin-based"
schema_type: "TechArticle"
---

# Unified Backend Platform · Architettura

Come posso integrare un nuovo sensore senza richiedere modifiche a ogni applicazione che ne usa i dati? Qui uso un esempio generalizzato del [framework backend di Delis](index.md) che ho realizzato in Vemar.

Quando un dispositivo cambia formato, la prima verifica riguarda il suo adattatore. Se cambia il significato della misura, occorre invece rivedere il contratto condiviso e i client che la interpretano. Il modello di riferimento seguente illustra opzioni progettuali e omette i dettagli interni e le configurazioni di esercizio.

<span id="dal-dispositivo-al-client"></span>

## Confini del modello di riferimento

Il plugin interpreta il protocollo della sorgente ed espone al nucleo risorse identificabili, proprietà e operazioni. I servizi condivisi gestiscono l’accesso e la persistenza; i client interrogano le risorse tramite REST e ricevono aggiornamenti via WebSocket. Il modello distingue queste responsabilità dal meccanismo che distribuisce gli eventi.

```mermaid
flowchart TB
  D[Dispositivo] --> P[Plugin di protocollo]
  P --> V[Validazione del contratto]
  V --> M[Modello condiviso]
  M --> S[(Persistenza)]
  M --> R[API REST]
  M --> E[Eventi WebSocket]
  R --> C[Client]
  E --> C
```

**Dal dispositivo al client:**

1. L’adattatore legge il messaggio nel formato della sorgente.
2. Il plugin associa il valore a una proprietà del modello comune e ne verifica la validità.
3. I servizi condivisi gestiscono l’accesso e la persistenza.
4. Il client interroga la risorsa o riceve aggiornamenti dello stato.

La separazione comporta un costo: ogni nuova proprietà richiede di decidere quali client possano interpretarla e come debbano comportarsi quelli precedenti.

## Modello delle risorse (astratto)

Un’interfaccia CRUD coerente può organizzare le risorse in un contesto di lavoro o di servizio, un’installazione o sito, un connettore o gateway e i singoli dispositivi. I nomi sono concettuali e non espongono l’API interna. Il contesto determina il perimetro di accesso, il connettore rappresenta il dominio esterno e il dispositivo normalizzato è la risorsa esposta alle applicazioni.

## Modello unificato dei dispositivi

Una rappresentazione generalizzata di un dispositivo distingue identità e metadati descrittivi, proprietà contenenti misure o stato, identificativi delle azioni e uno schema dichiarativo di presentazione. Una modifica alla descrizione o alla codifica può essere circoscritta a un adattatore; una modifica semantica richiede il coordinamento tra API e client.

L’[esempio di interfaccia dichiarativa](ui-schema.md) mostra come il client possa distinguere una proprietà da un’azione consentita senza incorporare il protocollo di ogni produttore.

## Prova di compatibilità tra versioni

Questo esempio riproducibile usa dati sintetici e codice dimostrativo indipendente dal framework di Vemar. Il client accetta esclusivamente misure istantanee in gradi Celsius. Una nuova sorgente rappresenta il valore in millesimi anziché in decimi.

| Ingresso | Risultato atteso sul contratto esistente |
| --- | --- |
| Formato precedente, 215 decimi | 21,5 °C |
| Nuova codifica, 21 500 millesimi | 21,5 °C |
| Stessa codifica, media su un intervallo | Rifiuto della conversione in misura istantanea |

La terza prova è decisiva. Se l’adattatore controllasse soltanto il numero, il client riceverebbe un dato plausibile e lo interpreterebbe in modo errato. La media richiede una proprietà distinta che espliciti l’intervallo di rilevazione.

```python
from decimal import Decimal
from unittest import TestCase

def instantaneous_celsius(raw, encoding, kind):
    if kind != "instant":
        raise ValueError("Expected an instantaneous reading")
    scale = {"tenths": 10, "thousandths": 1000}
    return Decimal(raw) / scale[encoding]

check = TestCase()
expected = Decimal("21.5")
check.assertEqual(instantaneous_celsius(215, "tenths", "instant"), expected)
check.assertEqual(instantaneous_celsius(21500, "thousandths", "instant"), expected)
check.assertRaises(ValueError, instantaneous_celsius, 21500, "thousandths", "mean")
```

Il frammento usa solo la libreria standard di Python. Le tre verifiche si concludono senza output se il contratto è rispettato.

<span id="dove-cercare-un-errore"></span>

## Ciclo di vita del plugin

L’integrazione descritta dal modello passa dalla verifica della configurazione all’inizializzazione, all’individuazione dei dispositivi, alla mappatura e alla pubblicazione. Si possono validare le strutture richieste prima di consentire al componente di pubblicare dati. I controlli a runtime esaminano poi le singole letture e azioni. La sola validazione strutturale non garantisce il corretto significato di una misura.

Se il messaggio originale è corretto ma il valore convertito è errato, esaminerei prima l’adattatore. Se la risposta REST è corretta ma l’interfaccia mostra un valore precedente, il controllo si sposta verso la distribuzione degli aggiornamenti e lo stato del client.

[Il ciclo di vita dei plugin](plugin-system.md) · [Dai dati all’interfaccia](ui-schema.md)

## Verificare che due canali descrivano lo stesso stato

REST restituisce un’istantanea; WebSocket consegna una sequenza di aggiornamenti. Un’interfaccia condivisa di pubblicazione e sottoscrizione è un’opzione del modello per distribuire le variazioni di stato a più consumatori.

```mermaid
sequenceDiagram
  participant UI as Client
  participant API as API REST
  participant CORE as Servizi condivisi
  participant P as Plugin
  participant WS as WebSocket
  UI->>API: Legge la risorsa
  API->>CORE: Interroga lo stato
  CORE-->>API: Istantanea
  API-->>UI: Stato corrente
  P->>CORE: Aggiornamento dispositivo
  CORE-->>WS: Variazione dello stato
  WS-->>UI: Aggiornamento
```

Confrontare risorsa, proprietà e momento della rilevazione aiuta a distinguere un evento obsoleto da un errore di interpretazione. Dopo una riconnessione il client può richiedere una nuova lettura e confrontarla con gli eventi ricevuti nel frattempo, se l’API definisce un criterio di ordinamento. Il solo invio degli aggiornamenti non garantisce una consegna coerente.

## Unità di esecuzione e isolamento

Configurazione e stato di integrazione separati riducono le dipendenze accidentali fra plugin. Un’unità di distribuzione può combinare il framework con un plugin. Le dipendenze condivise, le risorse di processo e le credenziali richiedono verifiche indipendenti nell’ambiente di esercizio.

Per riprodurre una regressione, terrei fissi l’ingresso e la configurazione variando soltanto la versione del plugin. Una prova con due sorgenti distinte può evidenziare stato condiviso accidentale; non dimostra l’isolamento di processo o delle credenziali.

## Configurazione, isolamento e distribuzione

Un piano di controllo ripetibile può organizzare la validazione, le prove controllate dei dispositivi, gli ambienti Compose, la costruzione delle immagini e l’orchestrazione per lo sviluppo. Sono opzioni progettuali per rendere riproducibili le integrazioni, non indicazioni che ogni destinazione sia stata utilizzata in produzione.

In Vemar ho introdotto Docker per condividere gli ambienti di sviluppo. Le scelte di distribuzione devono considerare anche i sistemi con risorse limitate: vanno misurati i limiti delle code, i ritardi di elaborazione, la compatibilità delle dipendenze e il comportamento durante il ripristino. Si veda [ambienti di sviluppo e collaudo](operations.md).

## Semantica degli errori (astratta)

Credenziali non valide, risorse non disponibili ed errori inattesi del server dovrebbero essere distinguibili senza rivelare dettagli interni sensibili. La diagnostica strutturata aiuta lo sviluppatore a rintracciare il guasto, mentre un messaggio pubblico sicuro ne identifica solo la categoria rilevante.

[Torna al caso studio Unified Backend Platform](index.md)
