---
title: "Unified Backend Platform · Il framework backend di Delis"
description: "Luca Atella ha concepito, progettato, realizzato e testato il framework backend di Delis in Vemar. Plugin IoT, API REST e WebSocket."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Unified backend architecture per sorgenti dati IoT eterogenee"
schema_type: "TechArticle"
---

# Unified Backend Platform · Il framework backend di Delis

[Delis](https://www.delis.app/) è un progetto di [Vemar S.a.s.](https://www.vemarsas.it/en) per l’integrazione di dispositivi connessi. Ho concepito, progettato, realizzato e testato il **framework che ne gestisce il backend**. Come Tech Lead ho coordinato un team di quattro persone e definito i contratti tra le integrazioni e le API.

## Come far dialogare dispositivi diversi con la stessa applicazione

Il backend riceve dati dai dispositivi e li rende disponibili alle applicazioni. Due sensori possono misurare la stessa grandezza e trasmetterla con protocolli e formati diversi. Se ogni nuova integrazione impone di modificare autenticazione, persistenza e client, il costo di aggiungere un dispositivo si distribuisce su tutta l’applicazione.

## La scelta progettuale

Per aggiungere una famiglia di dispositivi ho previsto tre livelli di integrazione.

- **Plugin.** Ogni integrazione interpreta il protocollo della sorgente e traduce i dati nel modello comune.
- **Nucleo del framework.** Ho centralizzato autenticazione, logica condivisa e accesso ai dati. Il codice specifico dei dispositivi rimane nei rispettivi adattatori.
- **API.** Ho definito interfacce REST e WebSocket per interrogare le risorse e ricevere gli aggiornamenti.

**Il compromesso.** Un modello comune semplifica il lavoro dei client, ma richiede di decidere quali caratteristiche appartengono a tutti i dispositivi e quali devono restare specifiche dei plugin.

## Evoluzione dei contratti tra backend e frontend

La decisione più delicata riguarda il punto in cui una modifica del dispositivo diventa una modifica dell’API. Una diversa codifica della stessa misura si può gestire nel plugin. Se un dispositivo comincia a inviare una media su un intervallo al posto di un valore istantaneo, il formato numerico può restare identico mentre cambia il significato della lettura.

In questo secondo caso occorre decidere come rappresentare l’intervallo e cosa restituire ai client che conoscono solo la misura istantanea. Riutilizzare lo stesso campo potrebbe produrre grafici formalmente validi ma fuorvianti. L’esempio è illustrativo e omette i dettagli interni di Delis.

[Prova di compatibilità in Python con dati sintetici](architecture.md#prova-di-compatibilita-tra-versioni)

## Coordinamento tecnico e collaudo

Come Tech Lead ho definito le interfacce tra frontend e backend e introdotto Docker per condividere gli ambienti di sviluppo. Per valutare una modifica al contratto considero insieme il messaggio di origine, la rappresentazione esposta dall’API e l’interpretazione del client.

Per rendere la verifica ripetibile da un collega servono la versione del plugin, la configurazione, il messaggio in ingresso e il risultato atteso. Al nuovo formato affianco un caso già supportato per controllare che le integrazioni esistenti conservino il comportamento previsto.

## Approfondimenti

[Architettura](architecture.md) · [Plugin](plugin-system.md) · [Interfacce dichiarative](ui-schema.md) · [Ambienti e test](operations.md)

## Modello di riferimento per sorgenti eterogenee

Le quattro responsabilità seguenti generalizzano il progetto per sistemi di integrazione analoghi. Sono **opzioni progettuali, non una descrizione di tutte le funzionalità distribuite in Delis**.

| Responsabilità | Scopo | Cosa verificare |
| --- | --- | --- |
| Acquisizione e adattatori | Interpretare i protocolli e identificare la sorgente | Gli ingressi noti producono le letture attese |
| Normalizzazione e validazione | Concordare unità, semantica e versioni del contratto | Le letture non valide o ambigue sono rifiutate o segnalate |
| Servizi condivisi | Gestire accesso, persistenza e stato | Un errore specifico di una sorgente non compromette i dati delle altre |
| Interfacce di servizio | Esporre risorse tramite REST e aggiornamenti tramite WebSocket | I client precedenti continuano a interpretare correttamente i campi supportati |

La pubblicazione delle variazioni tramite un’interfaccia comune a eventi o la scalabilità indipendente dell’acquisizione sono possibili estensioni. Né il rilascio senza interruzioni né il confinamento dei guasti derivano automaticamente da un modello a plugin: dipendono dall’ambiente di esecuzione, dal modello dello stato e dalle relative prove.

L’[approfondimento architetturale](architecture.md) esamina questi confini attraverso un esempio di compatibilità e distingue le verifiche che richiedono un ambiente di esercizio.

**Il tuo team sta integrando una nuova famiglia di dispositivi?** Scrivimi che cosa cambia nei dati in ingresso e quali applicazioni devono continuare a riceverli.

[Scrivimi](mailto:info@atellaluca.com?subject=Delis){ .md-button .md-button--primary } [Altri modi per contattarmi](../../contact.md)
