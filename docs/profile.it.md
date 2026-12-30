---
title: "Competenze tecniche | Luca Atella"
description: "Competenze di Luca Atella documentate con Unified Backend Platform, integrazioni IoT, AWS, strumenti Python, sistemi embedded e diagnostica."
image: "assets/luca-atella-portrait.jpg"
image_alt: "Ritratto di Luca Atella, Software Architect e Backend Engineer"
schema_type: "ProfilePage"
---

# Architettura software e ingegneria dei sistemi

Progetto backend Python per sistemi in cui dispositivi, servizi e interfacce utente evolvono con tempi diversi. Definisco i dati che ciascun componente può scambiare, le operazioni disponibili e le condizioni che richiedono una modifica dei client.

## Progettazione e coordinamento tecnico

In Vemar ho coordinato quattro persone e definito i contratti tra frontend e backend. Quando cambia il formato di un messaggio, verifico quali componenti devono adeguarsi e quali interfacce possono restare stabili. Nel [framework di Delis](case-studies/unified-backend/index.md) questa scelta ha determinato la struttura dei plugin e dei servizi condivisi.

## Sviluppo e rilascio

Sviluppo API Python con FastAPI e Flask. Uso PostgreSQL, MongoDB e DynamoDB e lavoro anche sulle interfacce React e TypeScript. Nella [piattaforma di Studio Lambda](case-studies/cloud-portable-fleet-platform/index.md) ho separato la logica applicativa dai servizi di archiviazione e definito l’infrastruttura AWS con CloudFormation.

Come autore e unico sviluppatore di [ImportSpy](case-studies/importspy/index.md) seguo anche la distribuzione di software per altri sviluppatori. Qui contano la stabilità delle interfacce, la leggibilità dei messaggi di errore e i test di regressione a ogni rilascio.

## Integrazione e diagnosi

Per localizzare un’anomalia seguo il percorso del dato. Nel [sistema di telemetria di Vemar](case-studies/fleet-tracking/index.md) questo significa confrontare il messaggio del localizzatore, il dato normalizzato e la risposta dell’API.

Gestisco sistemi Linux e Windows, ambienti virtuali KVM/QEMU e servizi basati su Docker, Nginx, VPN e Nextcloud. Durante una [migrazione](case-studies/agenzia-entrate-runtime-isolation/index.md) conservo una copia di recupero e verifico con l’utente file, permessi e accesso alle applicazioni.

## Ricerca e sperimentazione

Con [HumaxGuardian](case-studies/humax-guardian/index.md) ho combinato firmware C++ su ESP32 e strumenti Python per acquisire e verificare una copia della memoria flash. Ho inoltre documentato un [modello di riferimento per sistemi IoT](case-studies/iot-data-aggregation-digital-twin/index.md).

[Esperienza professionale](about.md) · [CV](cv.md) · [Contatti](contact.md)
