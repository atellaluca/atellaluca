---
title: "Studio Lambda | Architettura FastAPI e distribuzione su AWS"
description: "Come Luca Atella ha separato logica applicativa, persistenza e runtime in un backend Python con FastAPI, DynamoDB, S3 e AWS Lambda."
image: "assets/images/case-studies/cloud-portable-fleet-platform/studio-lambda-production.png"
image_alt: "Architettura in produzione di Studio Lambda su AWS"
schema_type: "TechArticle"
---

# Studio Lambda · Architettura di un backend Python su AWS

Da marzo a giugno 2026 ho frequentato il percorso **AI & Cloud Architecting on AWS** di [MT Academy](https://mtacademy.regione.basilicata.it/). Durante il percorso ho collaborato con [Studio Lambda](https://studiolambda.net/) alla realizzazione di un gestionale per la flotta aziendale. Ho progettato l’architettura, sviluppato il backend e il frontend e curato il rilascio su AWS. Oggi **50 dipendenti utilizzano il sistema per gestire a rotazione 15 veicoli**.

## Quali componenti servivano per il rilascio

Nella proposta iniziale avevo separato le funzioni gestionali dall’acquisizione dei dati di bordo. Studio Lambda ha dato priorità al gestionale. Ho quindi progettato le API e la persistenza in modo che l’applicazione potesse operare senza dipendere da un flusso di telemetria. Il servizio di integrazione con i localizzatori è rimasto nella proposta.

## Separare il codice applicativo dai servizi AWS

Il backend deve poter funzionare in due ambienti diversi. In locale eseguo l’applicazione come servizio web con Uvicorn. In produzione la eseguo su AWS Lambda. Ho mantenuto un’unica applicazione FastAPI, isolando le differenze tra gli ambienti nei componenti che gestiscono le richieste HTTP, la persistenza e l’archiviazione dei file.

Ho sviluppato il frontend con React e TypeScript. Nel backend uso Pydantic per validare i dati delle API e JWT per l’autenticazione.

## Contratti di persistenza e adattatori

Ho definito le operazioni di accesso ai dati con interfacce Python basate su `Protocol`. I servizi applicativi dipendono da queste interfacce. Le classi che implementano i repository traducono le operazioni in chiamate a DynamoDB e ricevono la configurazione delle tabelle tramite `DynamoDbConfig`.

Per i file ho definito un contratto distinto, `ReceiptPhotoStorage`. L’adattatore `S3ReceiptPhotoStorage` gestisce la comunicazione con il servizio di archiviazione. In locale uso MinIO, compatibile con le API S3, e in produzione Amazon S3. Configuro l’endpoint in base all’ambiente senza modificare il servizio che richiede il salvataggio del file.

## Architettura in produzione

Il browser scarica il frontend React tramite CloudFront e invia le richieste alle API FastAPI. Su AWS Lambda, Mangum adatta gli eventi al formato ASGI. Il backend usa DynamoDB per i dati applicativi e S3 per i file.

![Il frontend React viene distribuito da S3 tramite CloudFront. Il browser chiama le API FastAPI su AWS Lambda, che accedono a DynamoDB e S3.](../../assets/images/case-studies/cloud-portable-fleet-platform/studio-lambda-production.png)

---

## Esecuzione locale e distribuzione in produzione

Docker Compose avvia DynamoDB Local e MinIO nell’ambiente di sviluppo. Per il rilascio preparo un’immagine del backend, la pubblico su Amazon ECR e la distribuisco su AWS Lambda.

Ho definito l’infrastruttura con CloudFormation, configurato la raccolta dei log con CloudWatch e automatizzato con script Bash il rilascio, l’inizializzazione dell’account amministrativo e la consultazione dei log.

## Verificare le autorizzazioni delle API

Il download di un report richiede due controlli distinti. L’applicazione deve identificare chi invia la richiesta e stabilire se può accedere a quello specifico documento. Per verificare la seconda decisione, i test del router FastAPI simulano il servizio applicativo e variano l’identità e il ruolo del richiedente.

| Richiesta di un report di viaggio | Risultato osservato in locale |
| --- | --- |
| L’utente richiede il proprio report | HTTP 200, documento PDF |
| Un amministratore richiede il report di un altro utente | HTTP 200, documento PDF |
| Un utente senza privilegi richiede il report di un altro utente | HTTP 403, accesso negato |

I tre casi sono passati nella verifica locale del backend. Per le risposte autorizzate i test controllano sia il tipo di contenuto sia l’intestazione del file PDF. La prova riguarda il comportamento dell’API con dati simulati. La configurazione delle autorizzazioni AWS e la persistenza in produzione richiedono verifiche separate.

## Portabilità e costi di manutenzione

La separazione dei repository richiede di mantenere sia i contratti sia le implementazioni. Il vantaggio è che una modifica alla configurazione delle tabelle resta circoscritta al livello di persistenza. La stessa logica applicativa viene eseguita in locale e su AWS.

Ho verificato questa architettura nei due ambienti descritti. Per sostituire DynamoDB con un altro database occorrerebbe implementare nuovi adattatori, migrare i dati e verificare che le operazioni conservino la stessa semantica.

## Presentazione { #presentation }

Il **21 maggio 2026** ho presentato il progetto a un evento di MT Academy presso la [Casa delle Tecnologie Emergenti di Matera](https://www.ctematera.it/).

[Altri talk e presentazioni](../../index.md#talks-presentations)

**Stai progettando un backend o valutando una migrazione?** Possiamo confrontarci sui vincoli delle API, sulle dipendenze infrastrutturali e sui requisiti di rilascio.

[Scrivimi](mailto:info@atellaluca.com?subject=Studio%20Lambda){ .md-button .md-button--primary } [Altri modi per contattarmi](../../contact.md)
