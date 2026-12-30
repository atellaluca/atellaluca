---
title: "Luca Atella | Software Architect e Backend Engineer"
description: "Luca Atella, Software Architect e Backend Engineer in Basilicata. Architetture Python, integrazione IoT, piattaforme AWS e ingegneria dei sistemi."
image: "assets/luca-atella-portrait.jpg"
image_alt: "Ritratto di Luca Atella, Software Architect e Backend Engineer"
schema_type: "ProfilePage"
hide:
  - navigation
  - toc
---

<div class="portfolio-home" markdown>
<div class="portfolio-hero" markdown>
<div class="portfolio-hero-copy" markdown>
<p class="portfolio-eyebrow">Software Architect &amp; Backend Engineer</p>

# Luca Atella

<p class="portfolio-lead">Progetto backend Python, framework modulari e API per sistemi distribuiti.</p>

In Vemar ho guidato un team di quattro persone e realizzato il framework backend di [Delis](case-studies/unified-backend/index.md) per integrare dispositivi IoT che comunicano attraverso protocolli diversi. Oggi progetto API e servizi cloud per imprese e team di sviluppo. Per [Studio Lambda](case-studies/cloud-portable-fleet-platform/index.md) ho seguito la realizzazione di un gestionale per la flotta aziendale, dalla definizione dell’architettura al rilascio su AWS.

<p class="portfolio-location">Basilicata, Italia · Collaborazioni da remoto e in modalità ibrida</p>

[Parliamo di un progetto](contact.md){ .md-button .md-button--primary }
[Esplora i progetti](#progetti-selezionati){ .md-button }

[Servizi per studi e imprese](servizi.md) · [Leggi il CV](cv.md) · [English version](/)

</div>
<div class="portfolio-identity" markdown>
![Ritratto di Luca Atella, Software Architect e Backend Engineer](assets/luca-atella-portrait.jpg){ width="1032" height="1280" fetchpriority="high" loading="eager" decoding="async" }
<p>Software Architect · Basilicata, Italia</p>
</div>
</div>

<div class="portfolio-proof-grid" markdown>
<div class="portfolio-proof" markdown>
**50 dipendenti**

usano la [piattaforma di Studio Lambda](case-studies/cloud-portable-fleet-platform/index.md) per gestire a rotazione 15 veicoli.
</div>
<div class="portfolio-proof" markdown>
**80 localizzatori**

collegati al [backend di telemetria](case-studies/fleet-tracking/index.md) che ho realizzato in Vemar.
</div>
<div class="portfolio-proof" markdown>
**4 persone**

nel team che ho [coordinato tecnicamente](about.md) in Vemar dal 2021 al 2024.
</div>
</div>

## Progetti selezionati

<div class="portfolio-card-grid" markdown>
<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">01 / Framework in produzione</p>

### Delis · Framework backend di Vemar

In Vemar ho concepito, progettato, realizzato e testato il framework backend di Delis. Ho separato i protocolli dei dispositivi dalle funzioni condivise, così da poter integrare nuovi sensori senza replicare la gestione degli accessi e dei dati.

<p class="portfolio-stack">Python · Plugin · REST · WebSocket</p>

[Esplora il framework →](case-studies/unified-backend/index.md)
</div>
<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">02 / Open source</p>

### ImportSpy

Ho ideato e sviluppato in autonomia uno strumento open source per verificare i plugin Python prima di caricarli. ImportSpy valuta il sorgente e le dipendenze rispetto a regole esplicite e motiva ogni decisione.

<p class="portfolio-stack">Python · Policy-as-code · JSON · SARIF</p>

[Segui una decisione →](case-studies/importspy/index.md)
</div>
<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">03 / Software aziendale</p>

### Studio Lambda · Backend Python su AWS

Ho separato le regole applicative dal codice che accede a DynamoDB e S3. Lo stesso backend FastAPI viene eseguito con Uvicorn in locale e su AWS Lambda in produzione.

<p class="portfolio-stack">FastAPI · React · AWS Lambda · DynamoDB</p>

[Esplora la piattaforma →](case-studies/cloud-portable-fleet-platform/index.md)
</div>
<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">04 / Intervento professionale</p>

### Applicativi fiscali in due studi di commercialisti

Ho completato la migrazione di una workstation preservando l’accesso agli applicativi fiscali di più annualità. Ho adattato alla nuova postazione le tecniche di isolamento Java sviluppate in un altro studio.

<p class="portfolio-stack">Windows · Java · JNLP</p>

[Esamina le verifiche →](case-studies/agenzia-entrate-runtime-isolation/index.md)
</div>
</div>

[Tutti i casi studio](case-studies/index.md) · [Telemetria](case-studies/fleet-tracking/index.md) · [Ricerca embedded](case-studies/humax-guardian/index.md) · [Digital Twin](case-studies/iot-data-aggregation-digital-twin/index.md)

## Cosa porto nel team

<div class="portfolio-proof-grid" markdown>
<div class="portfolio-proof" markdown>
### Analisi dei processi

Con chi svolge il lavoro individuo i passaggi manuali, i dati duplicati e le operazioni che devono restare disponibili durante una modifica.
</div>
<div class="portfolio-proof" markdown>
### Decisioni architetturali

Confronto il costo di adattare il software esistente con quello di sviluppare e mantenere una nuova integrazione. Definisco i contratti tra i sistemi coinvolti.
</div>
<div class="portfolio-proof" markdown>
### Coordinamento tecnico

In Vemar ho definito le API con cui frontend e backend scambiano dati e introdotto Docker per rendere riproducibili gli ambienti del team.
</div>
</div>

[Servizi professionali](servizi.md) · [Il mio metodo](methodology.md) · [Profilo tecnico](profile.md) · [Percorso e certificazioni nel CV](cv.md) · [Chi sono](about.md)

## Talk e presentazioni { #talks-presentations }

<div class="portfolio-proof" markdown>
### ImportSpy — GDG Basilicata

**Flash Talks Arena · 20 maggio 2025** — *Quando i moduli Python sanno dire “no”*. Ho presentato la prima versione di ImportSpy, che verificava i requisiti durante l’esecuzione. Nella [versione 0.5](case-studies/importspy/index.md) ho introdotto un controllo prima del caricamento del modulo.

[Presentazione originale — Italiano (PDF) →](assets/talks/importspy-gdg-basilicata-it.pdf) · [Dettagli dell’evento](https://gdg.community.dev/events/details/google-gdg-basilicata-presents-flash-talks-arena/)
</div>
<div class="portfolio-proof" markdown>
### Studio Lambda · MT Academy

**21 maggio 2026 · [Casa delle Tecnologie Emergenti di Matera](https://www.ctematera.it/)** — Ho presentato il gestionale sviluppato con Studio Lambda nel percorso cloud di MT Academy. Il progetto è oggi in uso in azienda.

[Leggi il caso Studio Lambda →](case-studies/cloud-portable-fleet-platform/index.md)
</div>

<div class="portfolio-contact" markdown>
<p class="portfolio-eyebrow">IL PROSSIMO PROGETTO</p>

## Stai cercando un backend engineer o un responsabile tecnico?

Mi interessa lavorare con team che sviluppano piattaforme Python, integrano sistemi esistenti o portano un servizio in produzione. Scrivimi del prodotto e della prima decisione tecnica da affrontare insieme.

[Scrivimi](mailto:info@atellaluca.com){ .md-button .md-button--primary }
[Scarica il CV in PDF](assets/cv/Luca-Atella-CV-IT.pdf){ .md-button }

Oppure [contattami su LinkedIn](https://www.linkedin.com/in/luca-atella/).
</div>
</div>
