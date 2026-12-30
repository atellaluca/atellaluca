---
title: "Fleet Telemetry Architecture | Real-Time GPS and CAN Bus Backend"
description: "Reference architecture for GPS and CAN bus telemetry: ingestion, normalization, event distribution, access control and failure diagnosis."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Fleet telemetry architecture for real-time GPS and CAN bus backend"
schema_type: "TechArticle"
---

# Telemetry backend architecture

For the [80-tracker project](index.md), I separated connections, message interpretation and access to readings. Each step supports a distinct diagnostic check.

The production experience described in the case study is separate from the reference architecture in this article. Event routing, stream processing and scaling strategies illustrate options for similar systems; the diagrams omit internal protocols and deployment details.

<span id="end-to-end-real-time-fleet-telemetry-backend"></span><span id="protocol-adaptation-and-parsing"></span>

## Ingestion Gateway and Persistent Connections

A socket connection transports messages, while the component that knows the protocol reconstructs frames and extracts GPS and CAN fields. An active connection does not establish that the reading was interpreted correctly.

For a reference gateway, intermittent mobile networks, message bursts, acknowledgements and bounded queues are important constraints. Flow control and recovery after disconnection need to be designed and tested; persistent connections alone do not guarantee low latency.

<span id="runtime-validation-and-governance"></span>

## Unified Telemetry Model and Normalization

To compare readings from different sources, the normalized record can contain a stable source identifier, observation time, reception time, measurement units, event type and schema version. For example, before comparing speed readings I check the unit and the time they refer to.

Runtime validation can check required fields, types, permissible ranges and schema versions. A structurally valid but semantically incorrect reading still requires comparison with known input. Invalid events should be reported with diagnostics without being promoted to valid current state.

<span id="service-layer-query-and-streaming-interfaces"></span>

## Persistence and query interfaces

In the original project the normalized data was stored and exposed through REST APIs. When a client shows an earlier position, I compare the stored record with the API response: this identifies the step requiring investigation.

The reference model also allows real-time streams or subscriptions for live dashboards. These interfaces must share the same interpretation of the underlying state with REST.

## From a reading to the current state

This reference model distinguishes observation time from arrival time. It illustrates an option for systems similar to the Vemar backend using synthetic values.

| Event | Observed | Received | Expected result |
| --- | --- | --- | --- |
| A | 10:02 | 10:03 | Update current state |
| B | 10:01 | 10:04 | Keep history without moving current state backwards |
| A repeated | 10:02 | 10:05 | Avoid a second update |

Ordering by arrival would incorrectly favour B. Comparing observations requires reliable timestamps for the same source. Detecting retransmissions also requires stable event identity because distinct messages may share a timestamp.

<span id="event-bus-and-fan-out"></span><span id="processing-pipelines"></span>

## High-Level Architecture

```mermaid
flowchart TB
  A[Device connections] --> B[Protocol adapters]
  B --> C[Normalization and validation]
  C --> D[Event bus]
  D --> E[Current state]
  D --> F[History and analytics]
  D --> G[Notifications]
  E --> H[Query API]
  F --> H
  D --> I[Live streams]
```

A gateway assembles messages from received socket data. An adapter interprets protocol fields; normalization assigns source, unit and time information. Separation distinguishes incomplete transmission from a formally valid but inconsistent reading.

A pub/sub bus can route validated events to independent consumers for current state, notifications and historical analysis, while streams can support live dashboards. The cost is explicit handling of delays, duplicates, retries and recovery after interruptions. Each consumer needs a defined delivery and ordering policy.

## Resilience and Failure Modes

With an intermittent source, the number of open connections says little about data freshness. I would compare the age of the last valid observation with the delay between reception and the update of current state. The first directs attention to the source, the second to processing capacity.

Bounded retries, idempotent handlers, backpressure and structured diagnostics are reference options for predictable degradation. Their effectiveness depends on the failure path, queue limits and measured processing behaviour.

## Scalability Strategy

Independent scaling of a gateway and the consumers is one option. Partitioning events by source identifier may preserve per-device ordering, but a few busy devices can overload a single worker. A useful test is to slow one consumer and observe its queue depth and delays in the other streams.

The project’s 80 trackers are a scope figure, not evidence that these scaling or resilience properties were verified under a specified workload.

## Security and Trust Boundaries

Identifying the device transmitting a reading and authorizing the client querying it are distinct decisions. In the proposed model, service endpoints check which fleet resources the requester can access; live subscriptions need the same scope checks. Where separate tenant contexts are required, test their isolation explicitly. This is a security requirement for the proposed model, not an audit of the production project.

## Technical scope

The reference design omits proprietary protocols and message formats, tracker brands and models, customer identifiers and deployment-specific information.

[My diagnostic method](../../methodology.md) · [Back to the telemetry case study](index.md)
