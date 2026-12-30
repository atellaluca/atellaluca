---
title: "Unified Backend Platform | Operations and testing"
description: "Delis backend at Vemar: reproducible development environments, controlled integration testing and reference deployment options."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Backend operations and developer experience for unified IoT platform"
schema_type: "TechArticle"
---

# Unified Backend Platform · Operations and testing

An integration that runs only on its author’s machine is hard for a colleague to diagnose. I use a generalized example from the [Delis backend framework](index.md) I built at Vemar.

Reproducing an integration failure requires a known configuration, repeatable input and an expected result. I introduced Docker workflows at Vemar to help the team share development environments. The workflows below explore reference options; they do not disclose the company's internal procedures.

<span id="why-operations-is-part-of-the-architecture"></span>

## Reproducing an integration failure

For an integration that fails only with a specific device family, I prepare a representative message and compare the expected value with the output returned by the plugin. I repeat it after a change with the same input and include a previously working case.

| Variable | What to keep or change |
| --- | --- |
| Source message and expected output | Keep fixed |
| Configuration and runtime dependencies | Record and reproduce |
| Plugin version | Change one version at a time |
| Previously supported message | Retest to detect regressions |

## Safe Device Testing via Action Sandbox

Reading state and sending a command have different consequences. In a reference test environment, I would route state-changing actions to a controlled substitute: this can check request parameters and expected responses before an interaction with the actual device. A simulation of a device cannot establish all of its real behaviour; separate real-device verification is required when control semantics matter.

## CLI as the Control Plane

A repeatable CLI can organize environment setup, contract validation, controlled device tests, Compose lifecycle operations and the construction of deployable artifacts. Development-oriented orchestration, such as a Kubernetes environment, is a further option in the reference design, not an asserted production deployment.

The goal is that a colleague can repeat a check using the recorded configuration, plugin version, input and expected output, without relying on manual setup kept only on the author's machine.

<span id="containerization-and-development-deployments"></span>

## Packaging Model: Deployable Units

One option is to package the framework and its plugin as a deployable unit, with separate configuration for each integration. Container images and reproducible local execution help control version and configuration drift. Independent upgrades and rollback require compatible contracts, preserved configuration and a tested recovery process; packaging alone does not guarantee them.

## Context Isolation

A useful test is to run two integrations with distinct configuration and inputs, then change the state of only one source and observe which resource receives the update. It can identify accidental shared state. Stronger isolation of credentials, libraries and process resources has to be assessed in the target environment.

<span id="lessons-learned"></span>

## Portability Across Heterogeneous Targets

The same operational approach can guide a server-class deployment or a resource-constrained target. Memory, queue sizes, processing latency, controlled concurrency and dependency compatibility are distinct constraints. I would test the expected workload and recovery from interrupted communication before drawing a conclusion about portability.

[Architecture and compatibility checks](architecture.md) · [Back to the Unified Backend Platform case study](index.md)
