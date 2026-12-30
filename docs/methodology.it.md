---
title: "Metodo | Dalla diagnosi alla verifica"
description: "Come Luca Atella affronta integrazioni, dipendenze e verifiche in Unified Backend Platform, ImportSpy, sistemi embedded e migrazioni professionali."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Metodo di Luca Atella per backend architecture"
schema_type: "TechArticle"
---

# Come lavoro

## 1. Definire il perimetro del sistema

Parto dalle operazioni che il sistema deve sostenere al rilascio e verifico da quali servizi dipendono. Con [Studio Lambda](case-studies/cloud-portable-fleet-platform/index.md) la distinzione tra gestione della flotta e acquisizione dei dati di bordo ha permesso di circoscrivere il progetto alle funzionalità scelte dall’azienda.

## 2. Scegliere quanto cambiare

Valuto il costo dell’intervento e quello della manutenzione successiva. In uno studio di commercialisti bastava isolare le versioni di Java richieste dai diversi programmi fiscali. Ho poi adattato il metodo per [migrare la postazione di un secondo studio](case-studies/agenzia-entrate-runtime-isolation/index.md#reuse).

## 3. Stabilire dove intervenire

Se cambia la codifica di una temperatura, posso correggere il componente che legge il sensore. Se cambia l’unità di misura, devo verificare anche come la interpretano le applicazioni. È il criterio che uso per definire [il confine tra plugin e servizi comuni](case-studies/unified-backend/plugin-system.md).

## 4. Rendere la verifica ripetibile

Definisco un dato di partenza, il risultato atteso e un caso che deve continuare a funzionare. Per [ImportSpy](case-studies/importspy/index.md) verifico anche un effetto indesiderato. Il controllo deve concludersi senza eseguire il codice del modulo, anche quando il modulo soddisfa i requisiti.

## 5. Preparare il passaggio in esercizio

Per un servizio web considero configurazione, rilascio e disponibilità dei log. Per una postazione concordo con l’utente quali pratiche riaprire, quali file verificare e come recuperare i dati se qualcosa va storto. La prova finale dipende dal lavoro che le persone devono poter riprendere.

[Parliamo della tua situazione](contact.md) · [Casi studio](case-studies/index.md)
