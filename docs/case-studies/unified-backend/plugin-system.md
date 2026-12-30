---
title: "Unified Backend Platform | Plugin system"
description: "Plugin contracts and lifecycle in a generalized reference model: validation, normalized interfaces, failure diagnosis and context isolation."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Plugin system architecture for governed backend integration platform"
schema_type: "TechArticle"
---

# Unified Backend Platform · Plugin system

In the [Delis backend framework](index.md) I developed at Vemar, each plugin translates device data into the format applications expect. I ask two questions about an integration: can it parse the message, and does the result satisfy the backend contract? A syntactically valid message can still carry the wrong unit.

The following reference model illustrates design options rather than disclosing internal implementation or deployment details.

<span id="why-the-plugin-system-matters"></span><span id="design-goals"></span><span id="plugin-as-a-first-class-component"></span><span id="unified-interface-to-the-core"></span>

## The contract between plugin and core

A plugin is a component that understands the protocol of its source. Its interface to the core defines stable resource identifiers, interpretable properties, available operations and, where needed, event subscriptions and a declarative presentation schema.

The core can use those abstractions without knowing the source protocol. The separation allows the mapping of a message to be tested independently from the client. A change to the meaning of a field still requires a contract review across plugin, API and consuming applications.

## Plugin Lifecycle

A repeatable lifecycle makes it possible to review the same classes of constraints for each new integration.

```mermaid
flowchart TB
  P[Plugin and configuration] --> V[Check required contract]
  V -->|valid| I[Initialize context]
  V -->|invalid| R[Reject and report]
  I --> D[Discover devices]
  D --> M[Map properties and actions]
  M --> O[Publish normalized resources]
```

| Phase | Question to verify |
| --- | --- |
| Configuration and contract | Are required settings, structures and lifecycle methods present? |
| Initialization and discovery | Can the source be reached and its devices identified? |
| Mapping | Do properties, units and actions match the agreed schema? |
| Publication | Are valid resources and updates exposed to the correct consumers? |

On disconnection, distinguish a temporarily unavailable source from an incompatible configuration. Retrying without changing the configuration may help in the first case, not the second. The lifecycle is illustrative, and its checks do not imply that importing arbitrary plugin code is safe.

## Runtime Contracts and Governance

In this model, contracts can constrain metadata, required methods, property types, action structures and [declarative UI schemas](ui-schema.md). A correctly typed value can still represent the wrong measurement. To identify that error, compare the result against a source message with known semantics.

A related question motivated [ImportSpy](../importspy/index.md): when can the host know whether a Python module satisfies its expectations? ImportSpy addresses pre-execution admission in a separate project. The analogy does not imply that its admission pipeline was deployed in Delis.

## Execution Context Isolation

Separate configuration and integration state reduce accidental coupling. Dependency conflicts, credentials and process resources depend on the execution environment and require independent verification. A plugin architecture alone is not a security sandbox.

## Error Handling and Failure Containment

To investigate a failure, I would send a malformed message to one integration and observe:

- the validation result and its diagnostics;
- the stored state for the affected resource;
- whether a different integration continues to publish the expected state.

This tests a particular failure path. Stronger claims of isolation under load or under an adversarial failure require evidence from the deployed runtime.

## Plugin Testing and Validation Workflow

A repeatable workflow can combine contract checks, controlled runtime tests, simulated lifecycle events and tests of actions against a non-production environment. Each check should record the plugin version, configuration, input and expected output, including a previously supported message.

<span id="lessons-learned"></span>

## Scalability Characteristics

Independent deployment, stateless execution where feasible, idempotent operations and asynchronous delivery of state changes are reference options. They can reduce coupling, at the cost of explicit handling of retries, ordering and queue limits. The consequences must be measured in the relevant deployment.

[Operations and testing](operations.md) · [Back to the Unified Backend Platform case study](index.md)
