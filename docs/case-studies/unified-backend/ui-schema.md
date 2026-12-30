---
title: "Unified Backend Platform | Declarative UI schema"
description: "A generalized declarative UI model for heterogeneous devices: property bindings, action authorization and backward-compatible schema evolution."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Declarative UI schema and widget DSL for heterogeneous device backends"
schema_type: "TechArticle"
---

# Unified Backend Platform · Declarative UI schema

How does an interface distinguish a value to display from a command to send? I use a generalized example from the [Delis backend framework](index.md) I built at Vemar.

A sensor exposes a reading, while an actuator may accept a command. A declarative schema can describe the difference to the frontend. The backend must still authorize each action. The following reference model and schema are illustrative and omit internal implementation details.

<span id="design-goals"></span>

## Why a Declarative UI Schema Exists

Hardcoding each device family in frontend code couples rendering choices to device protocols. A compact, declarative schema can describe controls, their layout, property bindings and action identifiers. The frontend implements shared rendering primitives instead of device-specific protocol handling.

## Conceptual Model

A device presents a state model (properties), a capability model (actions) and a presentation model (widget schema). A temperature value needs a reading and unit, whereas a control command also needs parameters, availability and authorization.

| Property or action | Interface | Service check |
| --- | --- | --- |
| Temperature | Value and unit | Type, unit and availability of reading |
| State | Indicator | Latest available update |
| Power on | Command | Permission and availability of the action |

## Core Schema Structure (Abstract)

The following deliberately simplified JSON schema illustrates the relationship; it is not Delis's internal schema.

```json
{
  "layout": {
    "vertical": {
      "elements": [
        {
          "tag": "switch",
          "tracker": "power_state",
          "listener": {
            "on": "turn_on",
            "off": "turn_off"
          }
        },
        {
          "tag": "number",
          "tracker": "temperature",
          "listener": {
            "has_changed": "set_temperature"
          }
        }
      ]
    }
  }
}
```

Here **tag** declares the rendering primitive, **tracker** binds it to a property, **listener** maps a UI event to an action identifier, and **layout** composes controls.

## Binding Properties to UI

Property updates can refresh a displayed value or state indicator. An interaction can request a change via an action, but it does not prove that the actual device state has changed. A client must distinguish a request, its outcome and a confirmed observation.

## Binding Actions to UI Events

The frontend invokes a declared action identifier without needing protocol-specific instructions. A switch may request `turn_on` or `turn_off`; a numeric input may request `set_temperature`. The plugin handles the device-specific operation, while the service decides whether the request is valid and permitted.

## Runtime Governance and Validation

Before rendering a control, the client can check known component types, mandatory fields and valid bindings. On receiving a request, the backend must check parameters, authorization, action availability and current device state. Conditions may have changed since the control was displayed; client-side validation is not authorization.

<span id="why-this-matters-architecturally"></span><span id="lessons-learned"></span>

## Evolution and Backward Compatibility

When a new type of control is added, an older client should retain access to fields it already understands. Additive extensions, compatible defaults and explicit schema versions are options. A test should cover both an older supported control and an unknown one, including how the client reports an unavailable action.

This is the trade-off: a small schema reduces device-specific rendering code, but it creates a shared contract that must itself evolve and be tested.

[Plugin contracts](plugin-system.md) · [Back to the Unified Backend Platform case study](index.md)
