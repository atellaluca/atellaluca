---
title: "Migrazione degli applicativi fiscali | Due studi di commercialisti"
description: "Come ho risolto le incompatibilità tra versioni di Java e completato la migrazione degli applicativi fiscali in un secondo studio di commercialisti."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Caso studio su isolamento runtime e compatibilità applicativi legacy"
schema_type: "TechArticle"
---

# Migrare una postazione senza perdere l’accesso agli applicativi fiscali

Ho completato la migrazione di una postazione Windows in uno studio di commercialisti. Per trasferire gli applicativi dell’Agenzia delle Entrate ho riutilizzato una procedura che avevo sviluppato in un altro studio. I due interventi avevano obiettivi diversi e un vincolo comune. Lo studio doveva poter lavorare anche sulle pratiche degli anni precedenti.

## Il primo studio e il conflitto tra versioni di Java

Sulla stessa postazione convivevano programmi per diverse annualità, tra cui IRAP 2019–2021, ISA e gli strumenti Desktop Telematico ed Entratel. Alcuni richiedevano versioni diverse di Java, l’ambiente software che permette di eseguirli. Cambiare la versione predefinita di Windows per avviare un programma poteva impedire il funzionamento di un altro.

Ho quindi esaminato come si avviava ogni applicazione e quale versione di Java utilizzava. Il criterio di riuscita era poter passare da un programma all’altro senza dover riconfigurare la postazione ogni volta.

## Come ho verificato la coesistenza dei programmi

Ho associato a ciascun applicativo il proprio ambiente Java e configurato separatamente i programmi avviati tramite JNLP e quelli distribuiti con LaunchAnywhere. Per Desktop Telematico ed Entratel ho considerato anche i requisiti delle connessioni TLS e dell’archivio dei certificati attendibili.

Dopo le modifiche ho eseguito verifiche incrociate sugli applicativi. I programmi di annualità diverse hanno potuto funzionare sullo stesso sistema Windows senza dipendere da un’unica configurazione globale di Java.

## La migrazione nel secondo studio { #reuse }

Questa volta occorreva trasferire l’ambiente di lavoro su un altro computer. Oltre ai dati servivano i programmi in grado di utilizzarli, con le rispettive dipendenze e modalità di avvio.

Ho adattato la procedura di isolamento alla configurazione della nuova postazione e completato la migrazione, compresi gli applicativi fiscali. L’esperienza del primo intervento mi ha permesso di distinguere quali impostazioni riguardavano il singolo programma e quali dipendevano dal computer di destinazione.

L’intervento ha riguardato la compatibilità tecnica dei programmi. Per approfondire il mio lavoro con gli studi professionali puoi leggere [come pianifico le migrazioni](../../about.md#continuity).

**Stai sostituendo una postazione dello studio?** Indicami quali programmi devono restare disponibili e in quali periodi un fermo creerebbe più difficoltà. Per il primo confronto bastano i nomi degli applicativi, senza dati dei clienti.

[Scrivimi](mailto:info@atellaluca.com?subject=Migrazione%20workstation){ .md-button .md-button--primary } [Altri modi per contattarmi](../../contact.md)
