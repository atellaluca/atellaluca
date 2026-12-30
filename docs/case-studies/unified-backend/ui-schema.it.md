---
title: "Unified Backend Platform | Interfacce dichiarative"
description: "Modello dichiarativo generalizzato per dispositivi eterogenei: associazione alle proprietà, autorizzazione delle azioni ed evoluzione compatibile dello schema."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Declarative UI schema e widget DSL per backend eterogenei"
schema_type: "TechArticle"
---

# Unified Backend Platform · Interfacce dichiarative

Come può un’interfaccia distinguere un valore da visualizzare da un comando da inviare? Qui uso un esempio generalizzato del [framework backend di Delis](index.md) che ho realizzato in Vemar.

Un sensore espone una lettura, un attuatore può accettare un comando. Uno schema dichiarativo può descrivere la differenza al frontend. Il backend deve comunque verificare che la singola azione sia consentita. Il modello e lo schema seguenti sono illustrativi e omettono i dettagli implementativi interni.

## Perché uno schema dichiarativo

Codificare ogni famiglia di dispositivi nel frontend lega le scelte di rappresentazione ai protocolli. Uno schema dichiarativo compatto può descrivere controlli, disposizione, associazioni alle proprietà e identificativi delle azioni. Il frontend implementa elementi di rappresentazione condivisi anziché gestire il protocollo di ogni dispositivo.

## Dalla proprietà al controllo

Un dispositivo presenta un modello dello stato (proprietà), delle capacità (azioni) e della rappresentazione (schema dei widget). Un valore di temperatura richiede una lettura e un’unità di misura, mentre un comando richiede anche parametri, disponibilità e autorizzazione.

| Proprietà o azione | Interfaccia | Verifica del servizio |
| --- | --- | --- |
| Temperatura | Valore e unità | Tipo, unità e disponibilità del dato |
| Stato | Indicatore | Ultimo aggiornamento disponibile |
| Accensione | Comando | Permessi e disponibilità dell’azione |

## Esempio illustrativo

Il seguente schema JSON volutamente semplificato illustra la relazione; non è lo schema interno di Delis.

```json
{
  "layout": {
    "vertical": {
      "elements": [
        {
          "tag": "switch",
          "tracker": "power_state",
          "listener": {
            "on": "turn_on",
            "off": "turn_off"
          }
        },
        {
          "tag": "number",
          "tracker": "temperature",
          "listener": {
            "has_changed": "set_temperature"
          }
        }
      ]
    }
  }
}
```

In questo esempio **tag** dichiara l’elemento di rappresentazione, **tracker** lo associa a una proprietà, **listener** collega un evento dell’interfaccia all’identificativo di un’azione e **layout** compone i controlli.

## Associare le proprietà all’interfaccia

Gli aggiornamenti delle proprietà possono rinfrescare il valore mostrato o l’indicatore dello stato. Un’interazione può richiedere una modifica tramite un’azione, ma non dimostra che lo stato effettivo del dispositivo sia cambiato. Il client deve distinguere la richiesta, il suo esito e una rilevazione confermata.

## Associare le azioni agli eventi dell’interfaccia

Il frontend invoca l’identificativo di un’azione dichiarata senza dover conoscere istruzioni specifiche del protocollo. Un interruttore può richiedere `turn_on` o `turn_off`; un controllo numerico può richiedere `set_temperature`. Il plugin gestisce l’operazione sul dispositivo, mentre il servizio decide se la richiesta è valida e consentita.

## Validare un comando

Prima di visualizzare un controllo, il client può verificare i tipi di componente conosciuti, i campi obbligatori e le associazioni valide. Quando riceve la richiesta, il backend deve controllare parametri, autorizzazioni, disponibilità dell’azione e stato corrente del dispositivo. Tra visualizzazione e richiesta le condizioni possono essere cambiate; la validazione lato client non equivale ad autorizzazione.

## Compatibilità

Quando si aggiunge un nuovo tipo di controllo, un client precedente dovrebbe conservare l’accesso ai campi che sa già interpretare. Estensioni additive, valori predefiniti compatibili e versioni esplicite dello schema sono opzioni percorribili. Una prova dovrebbe coprire sia un controllo precedente supportato sia uno sconosciuto, verificando come il client segnala un’azione non disponibile.

Il compromesso è questo: uno schema piccolo riduce il codice di rappresentazione specifico del dispositivo, ma introduce un contratto condiviso che deve essere mantenuto e collaudato durante la sua evoluzione.

[Contratti dei plugin](plugin-system.md) · [Torna al caso studio Unified Backend Platform](index.md)
