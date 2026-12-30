---
title: "Migrating tax applications | Two accounting firms"
description: "How I resolved Java version conflicts and applied the same approach to migrate tax software at a second accounting firm."
image: "assets/luca-atella-software-architect-backend-platform-engineer.png"
image_alt: "Case study on runtime isolation and legacy application compatibility"
schema_type: "TechArticle"
---

# Moving a workstation while retaining access to tax applications

I completed a Windows workstation migration at an accounting firm. To transfer applications from the Italian Revenue Agency, I adapted a procedure I had developed at another firm. Both firms needed to continue working with records from previous tax years.

## The first firm and the Java version conflict

One workstation ran IRAP applications for 2019–2021, ISA, Desktop Telematico and Entratel. Some required different versions of Java, the software environment they run in. Changing the system default to launch one application could prevent another from working.

I traced how each program started and which Java version it used. The acceptance criterion was that staff could switch between applications without reconfiguring the workstation each time.

## Verifying that the applications could run side by side

I assigned each application its own Java runtime and configured JNLP launchers separately from applications packaged with LaunchAnywhere. For Desktop Telematico and Entratel I also considered TLS connection requirements and the trusted certificate store.

I then cross-checked the applications. Software for different tax years could run on the same Windows system independently of a single global Java configuration.

## Moving to a new workstation at the second firm { #reuse }

The second firm needed to move the working environment to a different computer. Access to the records depended on transferring the applications that could read them, along with their dependencies and launch settings.

I adapted the isolation procedure to the new workstation and completed the migration, including the tax applications. My work at the first firm helped me distinguish application-specific settings from those that depended on the destination computer.

This engagement covered technical compatibility. Read more about [how I approach workstation migrations](../../about.md#continuity).

**Replacing a workstation?** Tell me which applications must remain available and when downtime would cause the most disruption. Application names are enough for a first conversation. Please leave out client data.

[Email me](mailto:info@atellaluca.com?subject=Migrazione%20workstation){ .md-button .md-button--primary } [Other ways to reach me](../../contact.md)
