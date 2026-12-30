---
title: "Unified Backend Platform | Architecture"
description: "Delis backend framework at Vemar: shared device models, compatibility checks, event updates and reference architecture boundaries."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Plugin-based unified backend system architecture"
schema_type: "TechArticle"
---

# Unified Backend Platform · Architecture

How can I integrate a new sensor without requiring changes in every application that uses it? I use a generalized example from the [Delis backend framework](index.md) I built at Vemar.

A format change starts with the adapter. A change in the meaning of a measurement also requires a review of the shared contract and its consumers. The following reference model illustrates design options; it omits private implementation details and deployment settings.

## High-Level Platform Architecture

A plugin interprets the source protocol and exposes identifiable resources, properties and operations to the core. Shared services manage access and persistence; clients query resources through REST and receive updates through WebSocket. The reference model separates those responsibilities from the event distribution mechanism.

```mermaid
flowchart TB
  D[Device] --> P[Protocol plugin]
  P --> V[Contract validation]
  V --> M[Shared model]
  M --> S[(Persistence)]
  M --> R[REST API]
  M --> E[WebSocket events]
  R --> C[Client]
  E --> C
```

**From the device to the client:**

1. The adapter reads the message in the source format.
2. The plugin maps the value to a property of the shared model and checks its validity.
3. Shared services manage access and persistence.
4. The client queries the resource or receives state updates.

The separation has a cost: each new property requires a decision about which clients can interpret it and what older clients should do.

## Resource Model (Abstract)

A consistent CRUD interface can organize resources into a workspace or service context, an installation or site, a connector or gateway, and individual devices. Those names are conceptual; they do not disclose the internal API. The context determines the scope of access, the connector represents the external domain and the normalized device is the resource exposed to applications.

<span id="declarative-ui-schema-widget-dsl"></span>

## Unified Device Model

A generalized device representation separates identity and descriptive metadata, properties containing measurements or state, action identifiers and a declarative presentation schema. A change in the description or encoding may be confined to an adapter; a change in semantics requires coordination across the API and its clients.

The [declarative UI example](ui-schema.md) shows how the client can distinguish a property from a permitted action without embedding each vendor's protocol.

## Checking compatibility across versions

This reproducible example uses synthetic data and standalone demonstration code independent of Vemar’s framework. The client accepts only instantaneous readings in degrees Celsius. A new source encodes values in thousandths instead of tenths.

| Input | Expected result under the existing contract |
| --- | --- |
| Original format, 215 tenths | 21.5 °C |
| New encoding, 21,500 thousandths | 21.5 °C |
| Same encoding, average over an interval | Reject conversion to an instantaneous reading |

The third check matters because validating only the number would pass a plausible but misleading value to the client. An average requires a separate property that specifies the measurement interval.

```python
from decimal import Decimal
from unittest import TestCase

def instantaneous_celsius(raw, encoding, kind):
    if kind != "instant":
        raise ValueError("Expected an instantaneous reading")
    scale = {"tenths": 10, "thousandths": 1000}
    return Decimal(raw) / scale[encoding]

check = TestCase()
expected = Decimal("21.5")
check.assertEqual(instantaneous_celsius(215, "tenths", "instant"), expected)
check.assertEqual(instantaneous_celsius(21500, "thousandths", "instant"), expected)
check.assertRaises(ValueError, instantaneous_celsius, 21500, "thousandths", "mean")
```

The snippet uses only the Python standard library. All three checks finish silently when the contract holds.

<span id="runtime-contracts-and-plugin-governance"></span>

## Plugin Model and Lifecycle

The reference integration proceeds from configuration checks to initialization, discovery, mapping and publication. Required structures can be validated before the component is allowed to publish data. Runtime checks then inspect individual readings and actions. Structural validation alone cannot establish that a measurement has the correct meaning.

If the raw message is correct but the converted value is wrong, I would examine the adapter first. If the REST response is correct but the UI shows an older value, the investigation moves to update distribution and client state.

[Plugin lifecycle and contracts](plugin-system.md) · [Data and interface bindings](ui-schema.md)

<span id="comparing-rest-and-websocket-state"></span>

## Real-Time Updates and Eventing

REST returns a snapshot; WebSocket delivers a sequence of updates. A shared pub/sub interface is a reference option for routing state changes to multiple consumers.

```mermaid
sequenceDiagram
  participant UI as Client
  participant API as REST API
  participant CORE as Core services
  participant P as Plugin
  participant WS as WebSocket
  UI->>API: Read resource
  API->>CORE: Query state
  CORE-->>API: Snapshot
  API-->>UI: Current state
  P->>CORE: Device update
  CORE-->>WS: State change
  WS-->>UI: Update
```

Comparing the resource, property and observation time helps distinguish an outdated event from a parsing error. After reconnection a client can request a fresh snapshot and reconcile buffered events if the API defines an ordering rule. Push updates alone do not guarantee consistent delivery.

## Execution Units and Context Isolation

Separate plugin configuration and integration state reduce accidental coupling. A deployment unit can combine the framework with a plugin. Shared dependencies, process resources and credentials require independent checks against the actual deployment environment.

I would keep input and configuration fixed and vary only the plugin version to reproduce a regression. A test with two distinct sources can expose accidental shared state; it does not demonstrate stronger process or credential isolation.

<span id="portability-across-heterogeneous-targets"></span>

## Control Plane: CLI, Compose, and Dev Deployment

A repeatable control plane can organize validation, controlled device tests, Compose environments, image builds and development-oriented orchestration. These are design options for making integrations reproducible, not a claim that every target was used in production.

At Vemar I introduced Docker to share development environments. The deployment choice must also account for resource-constrained targets: queue limits, processing delays, dependency compatibility and recovery behaviour need measurement. See [operations and testing](operations.md).

## Error Semantics (Abstract)

Invalid credentials, unavailable resources and unexpected server errors should be distinguishable without disclosing sensitive implementation details. Structured diagnostics can help developers trace a failure while a safe public error identifies only the relevant class of problem.

[Back to the Unified Backend Platform case study](index.md)
