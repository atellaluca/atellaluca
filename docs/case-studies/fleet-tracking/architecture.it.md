---
title: "Architettura Fleet Telemetry | Backend Real-Time GPS e CAN Bus"
description: "Architettura di riferimento per telemetria GPS e CAN bus: acquisizione, normalizzazione, distribuzione degli eventi, controllo degli accessi e diagnosi dei guasti."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Architettura fleet telemetry backend GPS e CAN bus"
schema_type: "TechArticle"
---

# Architettura del backend di telemetria

Nel [progetto per 80 localizzatori](index.md) ho separato la gestione delle connessioni, l’interpretazione dei messaggi e la consultazione delle letture. Ogni passaggio consente una verifica diversa.

L’esperienza in produzione descritta nel caso studio è distinta dall’architettura di riferimento di questo articolo. Distribuzione degli eventi, elaborazione dei flussi e strategie di scalabilità illustrano opzioni per sistemi analoghi; i diagrammi omettono protocolli interni e dettagli di esercizio.

## Ricezione e interpretazione

La connessione via socket trasporta il messaggio, mentre il componente che conosce il protocollo ricostruisce i messaggi e distingue i campi GPS e i dati provenienti dalla rete CAN del veicolo. Una connessione attiva, da sola, non dimostra che la lettura sia stata interpretata correttamente.

Per un gateway di riferimento, interruzioni della rete mobile, picchi di messaggi, conferme di ricezione e code limitate sono vincoli importanti. Controllo del flusso e ripristino dopo una disconnessione devono essere progettati e collaudati; le sole connessioni persistenti non garantiscono una latenza ridotta.

## Normalizzazione e verifica

Per confrontare letture provenienti da sorgenti diverse, il record normalizzato può contenere un identificativo stabile della sorgente, l’istante di rilevazione e di ricezione, le unità di misura, il tipo di evento e la versione dello schema. Un esempio è la velocità: prima di confrontare due letture verifico l’unità di misura e il momento a cui si riferiscono.

La validazione a runtime può verificare campi obbligatori, tipi, intervalli ammessi e versioni dello schema. Una lettura strutturalmente valida ma semanticamente errata richiede comunque un confronto con un ingresso noto. Gli eventi non validi dovrebbero essere segnalati con informazioni diagnostiche senza diventare stato corrente valido.

## Memorizzazione e consultazione

Nel progetto originale il backend salva il dato normalizzato e lo espone tramite API REST. Quando un client mostra una posizione precedente, confronto il record salvato con la risposta restituita al client: questo permette di circoscrivere il passaggio da esaminare.

Il modello di riferimento prevede come opzione anche flussi in tempo reale o sottoscrizioni per le dashboard. Queste interfacce devono condividere con REST l’interpretazione dello stato sottostante.

## Dalla lettura allo stato corrente

Nel modello di riferimento seguente distinguo l’istante della rilevazione da quello della ricezione. Il modello illustra opzioni per sistemi analoghi a quello di Vemar. I valori sono sintetici.

| Evento | Rilevazione | Arrivo | Esito atteso |
| --- | --- | --- | --- |
| A | 10:02 | 10:03 | Aggiorna lo stato corrente |
| B | 10:01 | 10:04 | Conserva nello storico senza arretrare lo stato |
| A ripetuto | 10:02 | 10:05 | Evita un secondo aggiornamento |

Usare l’ordine di arrivo come criterio di aggiornamento farebbe prevalere B. Confrontare le rilevazioni richiede però timestamp affidabili per la stessa sorgente. Per riconoscere una ritrasmissione serve anche un’identità stabile dell’evento: due messaggi distinti possono condividere lo stesso orario.

## Separare acquisizione e distribuzione

```mermaid
flowchart TB
  A[Connessioni dei dispositivi] --> B[Adattatori di protocollo]
  B --> C[Normalizzazione e validazione]
  C --> D[Bus degli eventi]
  D --> E[Stato corrente]
  D --> F[Storico e analisi]
  D --> G[Notifiche]
  E --> H[API di consultazione]
  F --> H
  D --> I[Flussi in tempo reale]
```

Il gateway ricostruisce i messaggi a partire dai dati ricevuti via socket. L’adattatore interpreta i campi del protocollo, mentre il livello di normalizzazione associa a ogni lettura una sorgente, un’unità e un riferimento temporale. Separare i passaggi distingue una trasmissione incompleta da un dato formalmente valido ma incoerente.

Un bus di pubblicazione e sottoscrizione può distribuire eventi validati a consumatori indipendenti per stato corrente, notifiche e analisi storica, mentre i flussi possono alimentare dashboard in tempo reale. Il costo è la gestione esplicita di ritardi, duplicati, tentativi successivi e recupero dopo interruzioni. Per ogni consumatore occorre definire le modalità di consegna e ordinamento.

<span id="ritardi-guasti-e-crescita-del-carico"></span>

## Ritardi e guasti

Con una sorgente intermittente, il numero di connessioni aperte dice poco sulla freschezza dei dati. Confronterei l’età dell’ultima rilevazione valida con il ritardo tra ricezione e aggiornamento dello stato. Il primo valore orienta l’indagine verso la sorgente, il secondo verso la capacità di elaborazione del backend.

Tentativi successivi limitati, gestori idempotenti, controllo della pressione sulle code e diagnostica strutturata sono opzioni del modello per degradare in modo prevedibile. La loro efficacia dipende dal percorso di errore, dai limiti delle code e dal comportamento di elaborazione misurato.

## Crescita del carico

Una possibilità è scalare indipendentemente gateway e consumatori. Distribuire gli eventi fra processi in base all’identificativo della sorgente può conservare l’ordine per dispositivo, ma pochi dispositivi particolarmente attivi possono sovraccaricare un singolo processo. Una prova utile consiste nel rallentare un consumatore e osservare l’accumulo della sua coda e il ritardo sugli altri flussi.

Gli 80 localizzatori descrivono il perimetro del progetto, non sono una prova che queste proprietà di scalabilità o resilienza siano state verificate sotto uno specifico carico.

## Accesso alle risorse

Identificare il dispositivo che trasmette una lettura e autorizzare il client che la consulta sono due decisioni distinte. Nel modello proposto, il servizio verifica quali risorse della flotta siano accessibili al richiedente; lo stesso criterio deve valere per le sottoscrizioni in tempo reale. Ove siano richiesti contesti distinti per più tenant, occorre verificarne esplicitamente l’isolamento. È un requisito di sicurezza del modello proposto, non un audit del progetto in esercizio.

## Perimetro tecnico

Il modello di riferimento omette protocolli e formati proprietari, marche e modelli dei localizzatori, identificativi dei clienti e informazioni specifiche di esercizio.

[Il mio metodo di diagnosi](../../methodology.md) · [Torna al caso studio di telemetria](index.md)
