---
title: "Unified Backend Platform · The backend framework for Delis"
description: "Luca Atella conceived, designed, built and tested the backend framework for Delis at Vemar. IoT plugins, REST APIs and WebSockets."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Unified backend architecture for heterogeneous IoT data sources by Luca Atella"
schema_type: "TechArticle"
---

# Unified Backend Platform · The backend framework for Delis

[Delis](https://www.delis.app/) is a connected device integration project by [Vemar S.a.s.](https://www.vemarsas.it/en). I conceived, designed, built and tested its **backend framework**. As Tech Lead I coordinated a four-person team and defined the contracts between integrations and APIs.

## The integration problem

The backend collects device readings and makes them available to applications. Two sensors can measure the same quantity and transmit it using different protocols and formats. If every integration requires changes to authentication, persistence and client code, adding a device affects the entire application.

## Design decisions

I designed three layers to handle new device families.

- **Plugins.** Each integration interprets a source protocol and translates its data into a shared model.
- **Framework core.** I centralized authentication, common application logic and data access. Device-specific code stays in the corresponding adapters.
- **APIs.** I defined REST and WebSocket interfaces for querying resources and receiving updates.

**The trade-off.** A common model simplifies client code but requires a deliberate choice about which properties all devices share and which belong in individual plugins.

## Evolving the contract between backend and frontend

The key decision is when a device change becomes an API change. A plugin can handle a new encoding of the same measurement. If a device starts reporting an average over an interval instead of an instantaneous value, the number can retain its original format while its meaning changes.

The team then needs to decide how to represent the interval and what to return to clients that only understand instantaneous readings. Reusing the field could produce a valid but misleading chart. This illustrative example omits proprietary details of Delis.

[Run the Python compatibility example with synthetic data](architecture.md#checking-compatibility-across-versions)

## Technical leadership and testing

As Tech Lead I defined the interfaces between frontend and backend and introduced Docker to share development environments. To assess a contract change I compare the source message, the API representation and the way the client interprets it.

A colleague reproducing a check needs the plugin version, configuration, input message and expected output. I pair the new format with a previously supported case to check that existing integrations retain their behaviour.

## Engineering notes

[Architecture](architecture.md) · [Plugins](plugin-system.md) · [Declarative UI](ui-schema.md) · [Operations and testing](operations.md)

<span id="high-level-architecture"></span><span id="plugin-based-ingestion-model"></span><span id="unified-data-model"></span><span id="runtime-validation-and-governance"></span><span id="scalability-and-fault-tolerance"></span><span id="why-this-architecture-matters"></span><span id="transferable-lessons"></span>

## Reference design for heterogeneous sources

The following four responsibilities generalize the project for similar integration systems. They are **design options, not a description of every feature deployed in Delis**.

| Responsibility | Purpose | What to verify |
| --- | --- | --- |
| Ingestion and adapters | Decode protocols and identify the source | Known inputs map to expected readings |
| Normalization and validation | Agree on units, semantics and contract versions | Invalid or ambiguous readings are rejected or reported |
| Core services | Manage access, persistence and state | A source-specific failure does not invalidate unrelated data |
| Service interfaces | Expose resources through REST and updates through WebSocket | Older clients continue to interpret supported fields correctly |

Publishing changes through a shared event interface or scaling ingestion independently are possible extensions. Neither uninterrupted deployments nor fault isolation follows automatically from a plugin model: both depend on the execution environment, the state model and the corresponding tests.

The [architecture notes](architecture.md) examine these boundaries through a compatibility example and describe which parts need separate operational verification.

**Is your team adding a new device family?** Tell me what changes in the incoming data and which applications depend on it.

[Email me](mailto:info@atellaluca.com?subject=Delis){ .md-button .md-button--primary } [Other ways to reach me](../../contact.md)
