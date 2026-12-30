---
title: "Telemetry from 80 trackers | GPS, CAN bus and REST APIs"
description: "Luca Atella designed and built the Vemar backend for 80 vehicle trackers, transforming GPS and CAN bus messages into records available through REST APIs."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Real-time fleet telemetry backend architecture by Luca Atella"
schema_type: "TechArticle"
---

# Telemetry from 80 trackers at Vemar

I designed and built the backend that receives tracker messages and makes GPS readings and data from the vehicle network, the CAN bus, available to applications.

## From device to application

Tracker messages follow the device protocol. An application requesting a position through an API needs consistent data even when the source format changes.

I separated socket communication from message parsing. The backend interprets, normalizes and stores the readings. Applications query them through REST APIs without implementing individual device protocols.

## Diagnosing a missing position

I first check whether the message arrived. I compare the raw reading with the normalized record in storage and finally check the API response. This helps distinguish a communications problem from a parsing or data access issue.

<span id="high-level-architecture"></span><span id="ingestion-over-persistent-connections"></span><span id="unified-telemetry-model"></span><span id="runtime-validation-and-data-governance"></span><span id="event-driven-processing-pipeline"></span><span id="service-interfaces"></span><span id="security-and-trust-boundaries"></span><span id="scalability-and-fault-tolerance"></span><span id="why-this-architecture-matters"></span><span id="transferable-lessons"></span><span id="technical-scope"></span>

## Reference model

The implementation above and the design options below are distinct. For similar telemetry systems, a persistent connection gateway can handle mobile network interruptions and a protocol adapter can interpret individual messages. Normalization and validation establish a common data contract; persistence and REST make the information available to consumers.

A publish/subscribe bus is a further option for separating acquisition from analytics, notifications and live dashboards. It introduces explicit responsibilities for duplicate messages, ordering, retries and slow consumers. Authentication of transmitting devices and authorization of clients accessing fleet resources are separate concerns.

The [architecture deep dive](architecture.md) examines a synthetic example of delayed and repeated readings and explains how to evaluate these design options. It omits proprietary protocols, tracker models, customer identifiers and deployment details. The scale of 80 trackers documents the original project's scope, not a performance benchmark.

[Architecture](architecture.md) · [Device integration in Delis](../unified-backend/index.md)

The [Studio Lambda platform](../cloud-portable-fleet-platform/index.md) is a separate project for bookings, assignments and trips.
