---
title: "Engineering skills | Luca Atella"
description: "Luca Atella’s engineering skills through Unified Backend Platform, IoT integration, AWS, Python tooling, embedded systems and diagnostics."
image: "assets/luca-atella-portrait.jpg"
image_alt: "Portrait of Luca Atella, Software Architect and Backend Engineer"
schema_type: "ProfilePage"
---

# Software architecture and systems engineering

I design Python backends for systems where devices, services and user interfaces evolve at different rates. I define what data each component can exchange, which operations it exposes and when a change requires client updates.

## Design and technical leadership

At Vemar I led a team of four and defined contracts between frontend and backend. When a message format changes, I consider which components need to adapt and which interfaces can remain stable. This shaped the plugin architecture and shared services of the [Delis framework](case-studies/unified-backend/index.md).

## Development and delivery

I build Python APIs with FastAPI and Flask. I use PostgreSQL, MongoDB and DynamoDB and also develop React and TypeScript interfaces. For [Studio Lambda](case-studies/cloud-portable-fleet-platform/index.md) I separated application logic from storage services and defined the AWS infrastructure in CloudFormation.

As the creator and sole developer of [ImportSpy](case-studies/importspy/index.md), I also ship software for developers. Stable interfaces, clear diagnostics and regression testing matter with every release.

## Integration and diagnosis

I trace data through a system to isolate failures. In [Vemar’s telemetry backend](case-studies/fleet-tracking/index.md) this means comparing the incoming tracker message, the normalized record and the API response.

I manage Linux and Windows systems, KVM/QEMU virtual machines and services using Docker, Nginx, VPNs and Nextcloud. During a [migration](case-studies/agenzia-entrate-runtime-isolation/index.md) I keep a recovery copy and check files, permissions and application access with the user.

## Research and experiments

For [HumaxGuardian](case-studies/humax-guardian/index.md) I combined C++ firmware on an ESP32 with Python tooling to acquire and verify a flash image. I also documented a [reference architecture for IoT systems](case-studies/iot-data-aggregation-digital-twin/index.md).

[Experience](about.md) · [CV](cv.md) · [Contact](contact.md)
