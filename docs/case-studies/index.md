---
title: "Engineering case studies | Luca Atella"
description: "Seven projects spanning cloud software, device integration, embedded research, Python admission control and workstation compatibility."
image: "assets/images/case-studies/cloud-portable-fleet-platform/studio-lambda-production.png"
image_alt: "Backend architecture and AWS case studies by Luca Atella"
schema_type: "CollectionPage"
---

# Engineering case studies

**Delis** shows how I designed a framework for integrating devices. **ImportSpy** documents my independent work on a tool for Python developers. **Studio Lambda** follows an MT Academy project through to production use.

<div class="portfolio-card-grid" markdown>

<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">SOFTWARE ARCHITECTURE</p>

## Delis · Vemar S.a.s.

I conceived, designed, built and tested the backend framework for Vemar’s Delis project. Its plugins translate device messages into a shared model for applications.

[Read the case · Delis →](unified-backend/index.md)
</div>

<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">OPEN SOURCE</p>

## ImportSpy · Python static analysis

I built a tool that checks code and dependencies before a module is loaded. The same decision can be read by a developer or processed by a continuous integration pipeline.

[Read the case · ImportSpy →](importspy/index.md)
</div>

<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">PRODUCTION APPLICATION</p>

## Studio Lambda · Python backend on AWS

I designed a FastAPI backend that runs the same application services locally and in production. Python interfaces and adapters isolate domain logic from DynamoDB and S3.

[Read the case · Studio Lambda →](cloud-portable-fleet-platform/index.md)
</div>

<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">BUSINESS CONTINUITY</p>

## Tax software at two firms

I resolved a Java version conflict and adapted the procedure to migrate a workstation at a second accounting firm.

[Read the case · Tax software at two firms →](agenzia-entrate-runtime-isolation/index.md)
</div>

<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">DEVICE INTEGRATION</p>

## Telemetry from 80 trackers

At Vemar I designed the data path from trackers to APIs so applications could use GPS and CAN bus readings independently of device protocols.

[Read the case · Telemetry from 80 trackers →](fleet-tracking/index.md)
</div>

<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">INDEPENDENT RESEARCH</p>

## HumaxGuardian · Firmware analysis

I developed C++ and Python tools to acquire and verify a receiver’s flash image before examining it offline.

[Read the case · HumaxGuardian →](humax-guardian/index.md)
</div>

<div class="portfolio-card" markdown>
<p class="portfolio-eyebrow">REFERENCE ARCHITECTURE</p>

## IoT data for a digital twin

A reference design for deciding which processing belongs near the sensors and which belongs in central services.

[Read the case · IoT data for a digital twin →](iot-data-aggregation-digital-twin/index.md)
</div>

</div>

[Discuss your project](../contact.md) · [How I work](../methodology.md)
