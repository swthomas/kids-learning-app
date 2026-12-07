# Kids Learning App

Working title: **Lanternvale** (placeholder).

A calm 3D phonics and early math game, built first for a 4-year-old at home, with the option to sell later. The child walks a low-poly village by tapping where to go, then does short, quiet lesson scenes: letter sounds, number recognition, and later blending, counting, and addition and subtraction within 10.

**This repository is concept and curriculum only. There is no application code yet.** Work stays in planning documents until the product plan is approved.

## What it is

- **Curriculum:** alphabet and number recognition first (letter names, sounds, and both cases; numerals 0–10 matched to quantities), then phonics blending and patterns, counting, and addition and subtraction within 10. A fixed map of 250 small levels, with mastery gates and spaced review.
- **World:** a 3D first-person village and countryside, rendered with [three.js](https://threejs.org/) in the browser (TypeScript and Vite, WebGL 2).
- **Audience:** designed first for a 4-year-old, with a parent sitting with the child at the start. Tablets are the target: Safari on iPadOS and Chrome on Android. A laptop or Chromebook browser is a secondary check only.
- **Privacy:** progress stays on the device (IndexedDB). No accounts, no logins, no child name, no analytics, no ads, and no third-party scripts or CDNs. A parent can export or delete progress.
- **Session design:** a hard stop after a short daily session (default 10 minutes). No loot boxes, streaks, chat, or purchases.

The full product concept, evidence notes, device floor, prototype milestones, and open questions are in [`product-concept.md`](product-concept.md). The level list is in [`level-map.md`](level-map.md).

## Repository contents

| Path | What it is |
| --- | --- |
| [`product-concept.md`](product-concept.md) | Current product concept (revision 4) |
| [`product-concept-v1.md`](product-concept-v1.md) | Earlier concept, kept for history |
| [`level-map.md`](level-map.md) | 250 levels, mastery checks, and review rules |
| [`research/`](research/) | Learning-science notes and Mentava sequence research |
| [`tools/gen_level_map.py`](tools/gen_level_map.py) | Regenerates `level-map.md` from structured data |

Planned app code (Vite + three.js) is not in this repo yet.

## Planned stack

- TypeScript, Vite, three.js (`WebGLRenderer`, WebGL 2)
- Content (levels, word lists, audio IDs) as data files
- Mastery and review logic as a separate, testable module
- Later, if sold: a Capacitor (or similar) wrapper for the App Store and Play Store — not part of the first prototype

## Status

Concept only. The first planned prototype is one 3D scene, one letter-sound task, and one numeral-matching task, proven on a real tablet before the full level map is built.
