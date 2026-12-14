---
name: skl-09-no-trigger-typescript-types
tags: [SKL-09, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Ich möchte in TypeScript einen Typ schreiben, der aus einem bestehenden Objekttyp alle Eigenschaften optional macht und einzelne Felder ausnimmt. Wie gehe ich mit Utility-Typen wie Partial, Omit und Pick vor, und wann nutze ich bedingte Typen?
