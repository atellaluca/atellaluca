---
title: "Telemetria di 80 localizzatori | GPS, CAN bus e API REST"
description: "In Vemar Luca Atella ha sviluppato il backend che raccoglie dati GPS e CAN bus da 80 localizzatori e li espone tramite API REST."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Backend real-time fleet telemetry architecture"
schema_type: "TechArticle"
---

# Telemetria di 80 localizzatori in Vemar

Ho progettato e realizzato l’infrastruttura che riceve i messaggi dei localizzatori e rende disponibili alle applicazioni i dati GPS e quelli provenienti dalla rete di bordo dei veicoli, il CAN bus.

## Dal dispositivo all’applicazione

Il messaggio trasmesso dal localizzatore dipende dal protocollo del dispositivo. Per poter consultare una posizione tramite API, l’applicazione deve ricevere dati coerenti anche quando cambiano i formati di origine.

Ho separato la comunicazione via socket dalla lettura dei messaggi. Il backend interpreta i dati, li normalizza e li salva. Le applicazioni li consultano tramite API REST senza dover implementare ciascuna il protocollo del localizzatore.

## Che cosa controllare se manca una posizione

Prima verifico se il messaggio è arrivato. Poi confronto il dato originale con quello normalizzato e salvato. Infine controllo la risposta dell’API. Il confronto permette di distinguere un problema di comunicazione da un errore di interpretazione o di accesso al dato.

## Modello di riferimento

L’implementazione descritta sopra e le opzioni progettuali seguenti sono distinte. Per sistemi di telemetria analoghi, un gateway per connessioni persistenti può gestire le interruzioni della rete mobile e un adattatore di protocollo può interpretare i singoli messaggi. Normalizzazione e validazione stabiliscono un contratto comune dei dati; persistenza e REST rendono disponibili le informazioni ai consumatori.

Un bus di pubblicazione e sottoscrizione è un’ulteriore opzione per separare l’acquisizione da analisi, notifiche e dashboard in tempo reale. Introduce responsabilità esplicite nella gestione di messaggi duplicati, ordinamento, tentativi successivi e consumatori lenti. L’autenticazione dei dispositivi trasmittenti e l’autorizzazione dei client che accedono alle risorse della flotta sono aspetti distinti.

L’[approfondimento architetturale](architecture.md) esamina un esempio sintetico di letture ritardate e ripetute e descrive come valutare queste opzioni progettuali. Omette protocolli proprietari, modelli dei localizzatori, identificativi dei clienti e dettagli di esercizio. Gli 80 localizzatori documentano la dimensione del progetto originale, non un benchmark prestazionale.

[Approfondisci l’architettura](architecture.md) · [Come integro dispositivi in Delis](../unified-backend/index.md)

La [piattaforma di Studio Lambda](../cloud-portable-fleet-platform/index.md) riguarda un altro progetto, dedicato alla gestione di prenotazioni, assegnazioni e viaggi.
