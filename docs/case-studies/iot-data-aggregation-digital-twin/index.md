---
title: "IoT Data Aggregation Architecture | Digital Twin Edge-to-Cloud Case Study"
description: "Luca Atella’s conceptual Digital Twin architecture: edge acquisition, ingestion, GraphQL, microfrontends, storage and governed AI access."
image: "assets/images/case-studies/iot-data-aggregation-digital-twin/iot-data-aggregation-digital-twin-edge-cloud-architecture.png"
image_alt: "Edge-to-cloud IoT data aggregation and Digital Twin architecture diagram"
schema_type: "TechArticle"
---

# IoT data for a digital twin

A digital twin represents a physical system through data. Temperature readings, images and coordinates have different formats, update frequencies and lifecycles. This reference design explores how to make them available together without treating every source as the same type of data.

<span id="context"></span><span id="my-role"></span>

## Context and contribution

I developed this proposal during a technical discussion involving CNR and Sviluppo Basilicata. It is a **conceptual architecture, not a production deployment or a claim of a delivered system**. My contribution was to design the boundaries between edge acquisition, ingestion, aggregation, APIs, visualization, storage and advanced processing.

<span id="problem-space"></span>

## Architecture Overview

![Edge-to-cloud IoT data aggregation architecture for Digital Twin systems with sensors, gateways, ingestion, GraphQL API, microfrontends and storage layers](../../assets/images/case-studies/iot-data-aggregation-digital-twin/iot-data-aggregation-digital-twin-edge-cloud-architecture.png)

The original concept sketch (above) is supplemented by the simplified responsibility diagram below. The proposed design separates physical acquisition from aggregation and application services; the API provides governed access for different consumers. The blockchain option shown in the original sketch is not part of the flow examined here; no implementation or evaluation is claimed.

```mermaid
flowchart TB
  subgraph EDGE[Edge acquisition]
    DEV[IoT devices, sensors, cameras] --> MESH[Local communication]
    MESH --> GW[Gateway]
    GW --> PIPE[Aggregation pipeline]
  end
  subgraph CLOUD[Central services]
    ING[Ingestion] --> APP[Application framework]
    APP --> LAYERS[Data-specific layers]
    APP --> API[GraphQL API]
    APP --> SG[Storage gateway]
    SG --> DBQ[Structured data queue] --> DB[(Database)]
    SG --> OBJQ[Object queue] --> STORE[(Object storage)]
  end
  PIPE --> ING
  API <--> MF[Microfrontends]
  API <--> AI[AI agent]
```

## Data Acquisition Layer

Gateways collect sensor readings through protocols such as BLE or Zigbee where appropriate, and can translate source-specific formats before forwarding them. The type and volume of camera data may require different connectivity and aggregation choices.

The architectural trade-off concerns maintenance and bandwidth. More edge processing can reduce central load, but increases the number of components to update and monitor in the field. The choice should reflect device constraints, interruption tolerance and the processing needed close to the source.

## Ingestion and Data Aggregation

Central services validate messages and direct them to processing layers appropriate for the type of data, such as real-time readings, GeoJSON or media. A common application framework can coordinate separate validation, processing and visualization strategies without requiring every source to share the same storage format or lifecycle.

## API and Application Framework

A GraphQL API is proposed as the query boundary. A dashboard may need current state, a map may need a geospatial projection, and analytics may need historical aggregates. The application framework coordinates those access patterns and separates consumers from the ingestion and storage implementation. Authorization and query cost still require explicit control.

## Microfrontend Strategy

Data-specific interfaces are an option for different interaction models: a real-time panel, a GeoJSON map and a media or domain-specific view. Independent evolution can reduce coupling, at the cost of shared API contracts, consistent navigation and coordination of common UI components.

## Storage Gateway

The storage gateway separates application logic from persistence choices. In the model, DB-oriented queues route structured records to a database; object-oriented queues route files, images or large payloads to object storage. The separation requires explicit handling of queue limits, failure recovery and any consistency relationship between a record and its corresponding object.

## AI and Advanced Processing

An AI agent appears as an additional consumer of the application API, not as a substitute for the framework or a bypass of its access rules. The model describes a possible access pattern for contextual processing. It does not claim that an AI integration was implemented or evaluated.

<span id="what-this-case-study-demonstrates"></span><span id="read-next"></span>

## Design Principles

The proposal makes boundaries explicit: edge versus central processing, data-specific handling versus a common API, application logic versus persistence, and visualization versus device protocols. These boundaries would need performance, resilience and access-control tests before any production adoption.

[Device integration in Delis](../unified-backend/index.md) · [Cloud-portable platform for Studio Lambda](../cloud-portable-fleet-platform/index.md) · [All case studies](../index.md)
