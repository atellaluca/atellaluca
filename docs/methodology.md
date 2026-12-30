---
title: "Method | From diagnosis to verification"
description: "How Luca Atella handles integration, dependencies and verification across Unified Backend Platform, ImportSpy, embedded systems and workstation migrations."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Luca Atella engineering methodology for backend architecture"
schema_type: "TechArticle"
---

# How I work

## 1. Define the scope of the system

I start with the operations the system must support at launch and identify their dependencies. For [Studio Lambda](case-studies/cloud-portable-fleet-platform/index.md), separating fleet management from vehicle data collection allowed me to deliver the functions the company prioritised independently of the proposed tracker service.

## 2. Decide how much to change

I weigh the cost of the intervention and future maintenance. At an accounting firm it was sufficient to isolate the Java versions required by different tax applications. I later adapted the method to [migrate a second firm’s workstation](case-studies/agenzia-entrate-runtime-isolation/index.md#reuse).

## 3. Locate the change

A change in temperature encoding may only affect the sensor adapter. A change in the unit of measurement calls for a review of how applications interpret it. This guides how I [divide responsibilities between plugins and shared services](case-studies/unified-backend/plugin-system.md).

## 4. Make verification repeatable

I define an input, an expected result and an existing case that must still work. With [ImportSpy](case-studies/importspy/index.md) I also check for unintended behaviour. The check must finish without running the module, even when it meets all requirements.

## 5. Prepare for operational use

For a web service I consider configuration, deployment and access to logs. For a workstation I agree with the user which records to reopen, which files to check and how to recover data if something goes wrong. The final check depends on the work people need to resume.

[Discuss your situation](contact.md) · [Case studies](case-studies/index.md)
