---
title: "Unified Backend Platform | Sistema di plugin"
description: "Contratti e ciclo di vita dei plugin in un modello di riferimento generalizzato: validazione, interfacce normalizzate, diagnosi degli errori e isolamento dei contesti."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Plugin system architecture per backend integration platform"
schema_type: "TechArticle"
---

# Unified Backend Platform · Sistema di plugin

Nel [framework backend di Delis](index.md) che ho sviluppato in Vemar, il plugin traduce i dati di un dispositivo nel formato atteso dalle applicazioni. Per valutare una nuova integrazione separo due domande: il plugin sa leggere il messaggio e il risultato rispetta il contratto del backend? Un messaggio sintatticamente valido può ancora avere un’unità di misura errata.

Il modello di riferimento seguente illustra opzioni progettuali senza esporre dettagli implementativi o configurazioni interne.

## Il contratto fra plugin e nucleo

Il plugin è un componente che conosce il protocollo della propria sorgente. La sua interfaccia verso il nucleo definisce identificativi stabili delle risorse, proprietà interpretabili, operazioni disponibili e, quando necessario, sottoscrizioni agli eventi e uno schema dichiarativo di presentazione.

Il nucleo può utilizzare queste astrazioni senza conoscere il protocollo di origine. Separare i compiti permette di testare la traduzione di un messaggio indipendentemente dal client. Una variazione del significato di un campo richiede comunque una revisione del contratto fra plugin, API e applicazioni che lo utilizzano.

## Il ciclo di vita

Un ciclo di vita ripetibile permette di esaminare le stesse categorie di vincoli per ogni nuova integrazione.

```mermaid
flowchart TB
  P[Plugin e configurazione] --> V[Verifica del contratto]
  V -->|valido| I[Inizializzazione contesto]
  V -->|non valido| R[Rifiuto e diagnostica]
  I --> D[Individuazione dispositivi]
  D --> M[Mappatura proprietà e azioni]
  M --> O[Pubblicazione risorse normalizzate]
```

| Fase | Domanda da verificare |
| --- | --- |
| Configurazione e contratto | Sono presenti impostazioni, strutture e metodi del ciclo di vita richiesti? |
| Inizializzazione e individuazione | La sorgente è raggiungibile e i dispositivi sono identificabili? |
| Mappatura | Proprietà, unità e azioni rispettano lo schema concordato? |
| Pubblicazione | Risorse valide e aggiornamenti sono esposti ai consumatori corretti? |

Alla disconnessione occorre distinguere una sorgente temporaneamente irraggiungibile da una configurazione incompatibile. Ripetere l’operazione senza cambiarla può essere utile nel primo caso, non nel secondo. Il ciclo di vita è illustrativo e i suoi controlli non implicano che sia sicuro importare codice arbitrario di un plugin.

<span id="limiti-della-validazione"></span><span id="una-domanda-comune-a-importspy"></span>

## Limiti della validazione e contratti a runtime

Nel modello, i contratti possono imporre vincoli a metadati, metodi richiesti, tipi delle proprietà, strutture delle azioni e [schemi dichiarativi delle interfacce](ui-schema.md). Un valore del tipo corretto può rappresentare la misura sbagliata. Per individuare l’errore va confrontato con un messaggio di cui si conosce il significato.

Una domanda collegata ha motivato [ImportSpy](../importspy/index.md): quando l’applicazione ospitante può sapere se un modulo Python soddisfa le sue aspettative? ImportSpy affronta l’ammissione prima dell’esecuzione in un progetto distinto. L’analogia non implica che la sua pipeline sia stata distribuita in Delis.

## Isolamento dei contesti di esecuzione

Configurazione e stato di integrazione separati riducono le dipendenze accidentali. Conflitti fra librerie, credenziali e risorse di processo dipendono dall’ambiente di esecuzione e richiedono verifiche indipendenti. Un’architettura a plugin non è, da sola, una sandbox di sicurezza.

## Gestione degli errori e confinamento dei guasti

Per esaminare un guasto, invierei un messaggio malformato a un’integrazione e osserverei:

- l’esito della validazione e la relativa diagnostica;
- lo stato salvato per la risorsa interessata;
- se un’altra integrazione continua a pubblicare lo stato atteso.

La prova verifica un percorso di errore specifico. Per sostenere proprietà più ampie di isolamento sotto carico o in presenza di un guasto intenzionale servono evidenze dall’ambiente di esercizio.

## Flusso di collaudo dei plugin

Un flusso ripetibile può combinare verifiche dei contratti, prove a runtime controllate, simulazione degli eventi del ciclo di vita e test delle azioni in un ambiente diverso dalla produzione. Ogni prova dovrebbe documentare la versione del plugin, la configurazione, l’ingresso e il risultato atteso, includendo un messaggio già supportato.

## Opzioni di scalabilità

Distribuzione indipendente, esecuzione senza stato quando possibile, operazioni idempotenti e distribuzione asincrona delle variazioni di stato sono opzioni del modello. Possono ridurre l’accoppiamento, al costo di gestire esplicitamente tentativi successivi, ordinamento e limiti delle code. Le conseguenze vanno misurate nell’ambiente pertinente.

[Ambienti e collaudo](operations.md) · [Torna al caso studio Unified Backend Platform](index.md)
