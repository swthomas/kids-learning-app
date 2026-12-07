# Product concept (first pass): a low-cost phonics + early math game for ages ~3–8

**Working title:** "Lanternvale" (placeholder)
**Date:** Saturday, December 5, 2026 (America/Denver)
**Status:** Concept only. No code. Written for Seth Thomas.

**Source files this is built on**
- `research/mentava.md` — cited below as **[M]**
- `research/learning-science.md` — cited below as **[LS]** (it carries the NRP, WWC, Ehri, Rosenshine, Kim et al., Hirsh-Pasek, AAP and other sources; I name them where used)

**Labels used in this document**
- **[Evidence]** = comes from the research files or a source I opened for this document.
- **[Design choice]** = my proposal. Not research. Meant to be tuned.
- **[Estimate]** = my rough guess with stated assumptions. Not a quote.

---

## 0. The idea in six lines

1. A structured, sounds-first phonics path and a number-sense math path, delivered as short daily lessons.
2. Wrapped in an explorable 2D world (Zelda-like map). Each lesson happens in a quiet, first-person "task scene."
3. The child can wander, but cannot skip teaching. Skills unlock in a fixed order through mastery gates.
4. A hard daily time cap. No loot boxes, streak pressure, ads, or chat.
5. Web first (Chromebook), installable later on tablets. Mostly offline. Almost no data collected.
6. Priced far below Mentava, and honest: no outcome claims until we measure our own results.

**Why this is a sane bet.** Mentava says its curriculum is "a typical, extremely structured phonics curriculum," and that a good phonics book plus a willing parent can get similar academic results; its edge is motivation and fun [M]. So the method is not secret. The things worth copying are the public sequence logic, an early blending focus, a readiness check, short daily sessions, and a clear finish line [M]. The $500/month price and the unpublished outcomes are what to avoid [M].

**What the evidence says the core must be** [LS]: systematic phonics (NRP; WWC Rec 3, strong evidence), phonemic awareness taught with letters (NRP), daily connected-text reading (WWC Rec 4, moderate), a number-sense progression for math (WWC *Teaching Math to Young Children* Rec 1, moderate), mastery gates and spaced review (Bloom; Kulik et al.; Cepeda; Dunlosky; Rosenshine). Apps show more reliable gains on constrained skills like letter-sounds, blending, counting, and facts (Kim et al., 2021), so the core loop targets those.

**Honest limit.** Mastery-learning effect sizes come mostly from older students [LS]. Computer-delivered phonemic awareness worked but transferred to reading less than live instruction (NRP, d = 0.33 vs. larger for other formats) [LS]. A game is not a scripted Direct Instruction curriculum [LS]. So we borrow the features (tight sequence, clear tasks, immediate correction, mastery) and we measure the result ourselves (section 8). We also keep a parent in the loop (read-aloud check-ins, co-play).

---

## 1. Curriculum scope and sequence

### Principles [LS]
- Fixed order, no buffet. One or two new things at a time. High success rate. Immediate correction. Mastery gates. Cumulative review every session.
- **Sounding out is the only way to get a word right.** Pictures are never a cue to guess the word (LS rule 7: Ehri; Adams on three-cueing).
- Sounds, not letter names, in early levels, and lowercase first. This follows Mentava's stated choices [M]; it is a design choice here, not proven superior.
- Math: no written equations until the child counts accurately and knows the last number said is the total (Frye et al. 2013; Clements & Sarama) [LS].

### Mastery gate (applies to every unit) — [Design choice, tunable defaults]
- A short gate check (about 10 items) on the new skills, mixed with a few review items.
- Pass = about 90% correct on new items across two separate days, plus no repeated misses on review items. The numbers are starting defaults to test, not research values.
- Fail = re-teach with a different example set, then retry the next day. No skip button. Parent sees "stuck" flag after 3 failed gates (see section 3).
- **Cumulative review:** every session opens with about 3 minutes of review drawn from a spaced schedule (items missed recently come back sooner; mastered items return at growing gaps). Unit gates also pull in items from earlier units. [LS: Rosenshine daily/weekly/monthly review; Cepeda; Dunlosky; NMAP]
- Fluency sprints (math facts, word lists) are short and only on items already accurate [LS: Fuchs et al. 2013; NMAP].

### Reading path (R-units)

| Unit | Focus | Key tasks | Heart words (examples; Seth/curriculum reviewer to finalize) |
|---|---|---|---|
| **R0 Sound Play** (short, ~1–2 weeks) | Listening skills: syllable clap, rhyme, first sound. Move to letters fast. | Match, clap, pick first sound | none |
| **R1 First sounds + blending** | 4–6 letter-sounds (e.g., a, m, s, t, i, n) and **continuous blending** of VC/CVC words left to right | Hear-and-pick sound; tap tiles to blend; first words | *a, the, I* |
| **R2 Short vowels, all consonants** | Remaining consonants and short vowels; CVC reading and spelling | Blend, segment, build words with tiles; real + nonsense words | *to, is, of, you* |
| **R3 CVC fluency + first decodable stories** | Word-list fluency; 6–12 word decodable sentences, then 2–4 sentence stories | Read, reread, read-aloud check-in | *was, said, he, she, we* |
| **R4 Digraphs and doubles** | sh, ch, th, wh, ck; ff, ll, ss; plural -s | Read/spell with pattern; word sorts | *they, have, are* |
| **R5 Blends** | Initial and final consonant blends (st, bl, nd, mp...) | Same pattern: read word list → short text | *do, from, was* (revisit) |
| **R6 Silent e** | CVCe words and contrast with CVC (cap/cape) | Build, read, sort | *some, come, one* |
| **R7 Vowel teams I** | ai/ay, ee/ea, oa/ow, ie/igh | Read/spell by pattern; short stories | *where, there, were* |
| **R8 Other vowels and r-controlled** | ar, or, er/ir/ur, oo, ou/ow, oi/oy, aw/au | Same | *your, would, could* |
| **R9 Longer words** | Syllable types, -ing, -ed, -er, un-, re-; soft c/g | Chunk-and-blend multisyllable words | as needed |
| **R10 Fluent reading + meaning** | Longer decodable and early-reader-level books; oral vocabulary; retell | Repeated reading, short retell, a few literal and simple inference questions | as needed |

Notes
- **Phonemic awareness (PA):** teach it **with letters** from R1 on. NRP found PA with letters transferred to reading with about twice the effect as PA without letters (d = 0.67 vs. 0.38), and that focusing on one or two PA skills (blending, segmenting) beat many at once [LS]. So R0 is short and the app focuses on blending and segmenting.
- **Phonics sequence:** the order above follows the generic logic in WWC and NRP (simple, high-utility patterns first; then more complex ones) [LS]. There is no single national sequence [LS]. We write our own sequence and do **not** copy Mentava's scope-and-sequence PDF. Its published order is similar in general shape (single letters → digraphs/blends → vowel teams, silent-e, r-controlled → irregular spellings) [M], which is normal for systematic phonics.
- **Decodables:** after each new pattern, the child reads isolated words with it, then a short text mostly made of taught patterns plus a few pre-taught heart words (WWC Rec 3; Cheatham & Allor 2012) [LS]. Evidence for decodability on long-term fluency is mixed, so decodability is one feature of text, not the only one [LS].
- **Heart words:** teach by mapping. Child taps the regular letters, and the app highlights the one unexpected part (e.g., the *a* in *was*). Then read and spell it. Do not teach a large bank of "sight words" as unanalyzed shapes before phonics is underway (Ehri; WWC Rec 3) [LS].
- **Fluency:** repeated reading of the same short text, with feedback (NRP: guided repeated oral reading helped word recognition, fluency, comprehension) [LS]. In-app, the child reads along, then rereads; the **parent read-aloud check-in** (section 3) supplies the live feedback. We do not rely on silent reading, which NRP found too weak to conclude on [LS].
- **Vocabulary and comprehension:** kept small and supported. Oral vocabulary, short retell, and a few questions tied to the text. WWC rates academic-language recommendations "minimal evidence," so these are add-ons to the decoding core, not the win condition [LS]. Parent read-alouds are encouraged in the reports (section 3).
- **Spelling/handwriting:** spelling by tapping tiles in-app. Handwriting is better done on paper; we provide printable pages later. [Design choice]
- **Finish line:** child reads grade-appropriate decodable and simple early-reader books independently, and passes the R10 gate. We do **not** promise a timeline. Mentava publishes "1 level a day ≈ 4 months" as a best-case pace and its best-case claims are company-reported only [M].

### Math path (M-units)

| Unit | Focus | Key tasks | Notes |
|---|---|---|---|
| **M0 Quantity sense** | Subitize 1–3 (perceptual), no counting | See it, say/tap how many; arrange dots | First step in WWC Rec 1 [LS] |
| **M1 Counting and cardinality** | Count to 10 then 20; one-to-one tagging; last number = total; count out N objects | Tap-to-tag counting, "give me 4" | Don't rush to equations [LS] |
| **M2 Compare** | More, fewer, same, within 10; order sets | Compare two sets by counting | WWC Rec 1 [LS] |
| **M3 Numerals** | Link quantities to numerals 0–10; ordering; number line to 10 | Match set↔numeral, order numerals | |
| **M4 Subitize to 5, part-whole** | Conceptual subitizing (2 + 3 = 5 in one look); decompose 5 and 10 | Ten-frames, "how many are hiding?" | Supports add/sub and place value [LS] |
| **M5 Add and subtract within 10 (meaning)** | Join/separate stories with objects; count on from the larger | Story scenes with sets, then number sentences | Strategies before speed [LS] |
| **M6 Teens and counting to 100** | Teens as "ten and ones"; count by 1s, 10s | Ten-frame teens; hundred chart skip-counting | Bridge to place value |
| **M7 Strategies within 20** | +0, +1, doubles, near-doubles, make-ten, related subtraction | Choose a strategy; explain with a model | Baroody: derive facts from patterns [LS] |
| **M8 Fact fluency** | Short, timed/speeded retrieval on facts already accurate (within 10, then 20) | 2–5 minute "quick-draw" rounds, no failure screen | Fuchs et al. 2013: speeded practice on top of number knowledge helped; keep brief [LS] |
| **M9 Place value to 100** | Tens and ones; compare two-digit numbers; add/subtract tens; two-digit add/sub without regrouping | Base-ten blocks | Whole-number knowledge is a base for later math (NMAP) [LS] |
| **M10 Place value to 1,000 and regrouping** | Hundreds; two-digit with regrouping | Base-ten blocks, then written | End of v1 scope |

Notes
- Number and operations is the core because it has the strongest evidence in the WWC math guide; geometry, patterns, measurement and data have only "minimal" evidence in that guide, so they are an **optional side strand after MVP** [LS].
- Word problems and open-ended problem solving are included, but as short supported items, not the main loop, because apps show smaller gains on unconstrained skills (Kim et al., 2021) [LS].
- Daily math time matters (WWC Rec 5, minimal evidence) [LS], so every session includes some math (section 2).

### Rule: reading and math each run on their own track
A child can be at R4 and M6 at the same time. Placement (section 3) sets both starting points. Gates are per track.

---

## 2. Game design

### Design goal
The world exists to **give a reason to do the lesson and a calm place to rest after it**. It is not the main attraction. LS rule 11: during a task the screen is quiet; rewards come after a complete, correct attempt; exploration must be easy to exit and must not be more stimulating than the lesson, or the lesson loses [LS: Hirsh-Pasek et al. 2015; AAP; AAP on e-book extras].

### World: "Lanternvale" (placeholder)
A friendly valley, seen top-down in 2D (Zelda-style overworld). Tone: warm, calm, nature and craft themes. No violence, no scary enemies, no politics or ideology, no religion. [Design choice] Characters are animals and village folk. A lantern-keeper guide character gives the day's job.

The map is divided into **regions that map to units**. A region's gate opens only when the unit's mastery gate is passed.

| Region | Track | Units |
|---|---|---|
| **Sound Meadow** | Reading | R0–R1 |
| **Wordwood** | Reading | R2–R3 |
| **Shell Shore** | Reading | R4–R5 (digraphs; blends) |
| **Echo Canyon** | Reading | R6–R8 (silent e, vowel teams, r-controlled) |
| **Long-Word Peak** | Reading | R9–R10 |
| **Counting Hills** | Math | M0–M3 |
| **Tenfold Orchard** | Math | M4–M6 |
| **Quickwater Mill** | Math | M7–M8 |
| **Tower of Tens** | Math | M9–M10 |
| **Home village (hub)** | Both | Hub, parent door, trophy shelf, daily-path lantern |

A region is a small set of screens (not a huge open world). That keeps art cost low and Chromebook performance safe (section 4).

### Quests
- **One quest = one lesson step.** "Fix the bridge by reading the right sound tiles." Quests appear **only in the daily path** (the lantern trail), in the teaching order. There is no quest board with a choice of skills.
- **Each unit = a quest line** with: Teach (model) → Guided practice → Independent practice → Gate check (the "guardian door").
- **Exploration frames lessons, but cannot skip them**
  - The daily path marker walks the child to the next quest. Free-roam is allowed **only after** the day's path is done, and only inside the remaining session time.
  - Locked regions are visible but closed. They open only by passing a gate. Children can look; they can't enter.
  - No new skills are learnable by exploring. Anything reachable by exploring is cosmetic or review (e.g., re-reading a decodable book already earned).
  - Gate failure routes to re-teaching, never to a skip.

### First-person task scenes (quiet and focused)
- When a quest starts, the view switches to a **first-person scene**: a door, a bridge, a mill wheel, a shelf, etc. Walking into the doorway "enters" the scene.
- **Layout:** one clear task, one prompt (recorded voice), a few large answer objects. Nothing else on screen is tappable. No background animation beyond a gentle idle. No music during the item (soft ambient between scenes only; parent can turn off). No fast cuts. [LS rule 11]
- **Feedback:** every item has a clear right answer. Correct = short soft sound, small visual confirmation, next item. Wrong = the app **models the process right away** (stretches and blends the word, recounts the set, shows count-on), then the child does it correctly. No red X and move on. No celebration of wrong answers. [LS rule 4]
- **Reading scenes:**
  - *Blend door:* sound tiles light up one by one as the voice says each sound; child slides a finger or the mouse through the tiles to blend; chooses the word from options that do not rely on a picture cue.
  - *Build bridge:* hear a word, tap-place letter tiles to spell it.
  - *Word shelf:* read isolated words with the new pattern, then a short decodable text. Child taps words to hear them only after trying.
  - *Heart-word gate:* tap the regular letters, then the "heart" letter.
  - Pictures illustrate the word **after** it is read. They must not be usable as a cue. [LS rule 7]
- **Math scenes:**
  - *Flash-and-say:* brief display of 1–3 (later 4–5, structured) objects; child taps the number.
  - *Count out:* tag each object; "give the gatekeeper 4 apples."
  - *Ten-frame workshop:* fill and read ten-frames; part-whole puzzles.
  - *Quick-draw (M8):* short speeded facts, no timer on screen that creates stress for the young; a soft progress bar only.
- **Co-play:** a "practice together" switch shows a small grown-up prompt line under the scene ("Ask: how many do you see?"). [LS rule 13]

### Rewards that do not hook kids
- **Earned only by completing the day's path,** not by playing longer.
- **Fixed and finite:** one reward per completed session, shown at the end: a map piece, a new cosmetic for the home village, or a new decodable book page unlocked in the child's shelf. Nothing random.
- **Allowed:** a trophy shelf of milestones (finished a unit, read a first book). These are visible progress, not currency.
- **Not allowed (hard rules):** loot boxes or random rewards; streak counters or "don't lose your streak" messages; daily login bonuses; countdown timers; spendable coins/gems; ads; in-app purchases visible to the child; chat or social features; push notifications to the child; autoplay of the next lesson. [LS: Hirsh-Pasek; AAP 2025 on engagement-based design]
- **Rewards never interrupt an item.** [LS rule 11]
- **No "come back tomorrow or lose X."** The next-day invitation is neutral ("See you tomorrow").

### Daily session cap with hard stop
- **Default 20 minutes total** for reading + math together, parent-adjustable (suggest range 10–30). [Design choice] Reference points: Mentava says most families use about 15–30 minutes a day [M]; AAP 2016 caps all screen use for ages 2–5 at about 1 hour/day, so this app should be a small slice of that [LS]; Fuchs et al.'s tutoring sessions were 30 minutes, with 5 of those on speeded practice [LS].
- At the limit the **current item finishes**, then a calm "all done for today" scene plays and the app locks until the next day. No override from the child. Parent PIN can add time (logged in report).
- No play after bedtime window (parent-set). AAP 2016: no screens during meals or 1 hour before bed [LS].

### One full session (20-minute default)

| Time | What happens |
|---|---|
| 0:00 | Child picks their avatar. Lantern-keeper: "Today's trail." Child walks the short path to the first quest (about 1 min, guided; no free-roam yet). |
| 1:00 | **Review gate (3 min):** about 6 letter-sounds/words and 3 math facts or counting items from the spaced schedule. Quiet first-person "guardian door." |
| 4:00 | **Reading quest (7 min), Unit R2 example:** Teach: voice models /d/ and blends *dog* slowly ("d-o-g"). Guided: child blends 3 words with help on error. Independent: 6 new CVC words (some nonsense words). Spelling: child builds *dig* from tiles. |
| 11:00 | **Math quest (5 min), Unit M5 example:** a story scene with 4 apples and 2 more. Child counts all, then counts on. 4 items with model-and-retry on errors. |
| 16:00 | **Reread (2 min):** a short decodable text built from taught patterns. Child reads, then rereads. Screen offers "Read it to a grown-up!" and shows the check-in button for the parent. |
| 18:00 | **Reward and rest (2 min):** a single new map piece/cosmetic. Child can walk around the village (free-roam) for the remaining time. |
| 20:00 | **Hard stop:** "All done for today. See you tomorrow." App locks. Parent report updates. |

The session is predictable, finite, and mixes new material with review. Mentava also positions itself as short, focused daily work [M]; this design makes the stopping point firmer.

---

## 3. Parent controls and progress reports

### Placement / readiness check (about 5–10 min, parent present)
- **Reading:** left-to-right tracking; letter-sound knowledge (sounds, not names); can the child blend two or three sounds. Mentava's readiness page uses letter-sound knowledge and left-to-right order [M]. Mentava Basics holds younger children on letter sounds until blending is developmentally possible [M]. We copy the idea: a **"Basics path"** (R0–R1 letter sounds, no pressure to blend) for children who are not ready, with a re-check every few weeks. [Design choice]
- **Math:** subitizing 1–3, counting objects to 10, numeral recognition, compare sets, simple add/sub with objects.
- Output: a start unit for reading and a start unit for math, plus "not ready yet" advice. Parent can override.
- **Honest framing:** age is a weak guide. Readiness matters more than age [M] (Mentava's own wording). Not for every child [M].

### Time and safety controls (PIN-protected "grown-up door")
- Daily cap (10–30 min), allowed hours / bedtime lock, which tracks are on, co-play prompts on/off, sound on/off.
- No ads, no external links, no chat, no purchases reachable from the child side.
- Multiple children: separate profiles under one family account, with individual progress.

### Progress reports
- **Now:** today's time, what was practiced, accuracy on new items vs. review.
- **Skills:** a map of units with status (not started / learning / passed gate / needs review), the actual letter-sounds and patterns known, math facts known, items missed most.
- **Flags:** "stuck" after 3 gate fails; "ready for more"; "sessions skipped this week." Language is neutral, no shaming or streak talk.
- **Weekly summary** (email optional): units passed, words read, suggested offline activities (read a library book together, count objects in the kitchen).
- **Printables (later):** decodable pages and a word list for the current unit; a handwriting page.
- **Export and delete** the child's data at any time.

### Read-aloud check-ins (the live-feedback loop)
After the reread step, the parent hears the child read the day's text and taps one of three buttons: *smooth*, *needed some help*, *needed a lot of help*. Optional note. The app uses this to decide whether to repeat the text tomorrow. This stands in for the teacher feedback in NRP's guided repeated oral reading finding [LS] without relying on speech recognition (section 4). It also keeps a parent in the loop, which supports Hirsh-Pasek's "socially interactive" criterion and AAP's shared-use guidance [LS]. [Design choice]

---

## 4. Tech approach (web first, Chromebook friendly)

> All items here are **[Design choice]** unless stated. I have not benchmarked anything yet. **Step 1 of the build is to test a prototype on the actual Chromebook Seth uses** (and one low-end model) before committing.

### Stack options
- **Language:** TypeScript. **Bundler:** Vite (or similar).
- **Rendering:** Keep it light. The overworld is a 2D tile map; first-person task scenes are **illustrated 2D layered scenes** (a "first-person look" using parallax and painted backdrops), not real-time 3D. This keeps art cheaper and Chromebook performance safe. Options for the engine: Phaser or PixiJS (2D canvas/WebGL), or plain DOM/Canvas for task scenes. Full 3D (Three.js) is possible but raises art cost and performance risk; defer unless there is a strong reason.
- **Why not heavy engines first:** Godot or Unity web exports exist but add large downloads and more performance variance on low-end Chromebooks. I have not tested either here. Treat as a later option.
- **Content as data:** units, items, audio IDs, decodable texts in JSON/YAML files, separate from game code. A curriculum writer (Seth or a hired reviewer) can edit content without touching code. Content review is the major quality gate.
- **Mastery engine:** a small, testable module: per-skill state (new, learning, review boxes with growing gaps), gate checks, and item selection. Unit-tested in isolation. This is the heart of the product; the world is a skin on it.

### Audio
- **Recorded human audio** for every phoneme, word, instruction, and feedback line. Clean, pure phonemes (not "muh" with an extra vowel) are important for blending. Use one or two consistent voices.
- Package as audio sprites for fast loading. Use Web Audio API. Offer captions for parent review.
- No text-to-speech for phonemes (not reliable for isolated sounds). [Design choice; verify with a quick test]

### Speech recognition: optional and later
- Speech recognition for young children is unreliable (per Seth's note; this is a design assumption, not a tested finding), so **the core loop never depends on it.** The parent read-aloud check-in (section 3) replaces it in v1.
- If added later, make it optional, low-stakes (never fail the child on a recognition miss), and evaluate privacy first. Browser speech recognition may send audio to a cloud service. **I have not verified how Chrome's speech recognition handles audio; check before use.** Under COPPA, "audio file where such file contains a child's image or voice" and "voiceprints" are personal information [16 CFR 312.2, eCFR, opened Dec 5, 2026], so this would add compliance work.

### Offline and storage
- **Progressive Web App (PWA):** service worker caches game assets and audio so lessons work without internet. Install to Chromebook shelf.
- **Local-first data:** progress stored in the browser (IndexedDB) on the device. Optional account/sync is a Phase 2 feature.
- Content packs by unit so the first load is small.

### Data and privacy (COPPA basics) — **not legal advice; get a lawyer's review before launch**
- COPPA covers operators of commercial sites and services directed to children under 13, or with actual knowledge they collect personal information from children under 13. The amended FTC rule took effect June 23, 2025, with the main compliance date April 22, 2026, which has passed [Federal Register, Apr 22, 2025; reginfo.gov; Finnegan, May 15, 2026; checked Dec 5, 2026].
- "Personal information" in the rule includes names, online contact information, persistent identifiers (cookies, IP addresses, device IDs), audio/video/photos of a child, geolocation, biometric identifiers, and information combined with these [16 CFR 312.2, eCFR, opened Dec 5, 2026].
- The amended rule changed notice, security, retention/deletion, parental-consent methods, and separate consent for sharing with third parties [law-firm summaries above]. I did not read the full rule text for these.
- **Minimal-data plan [Design choice]:**
  - v1: local-only. No child account. No child name required (nickname or avatar only). No child email. No analytics SDKs, no ad or tracking scripts, no third-party fonts or CDNs that log visitors.
  - Parent account (Phase 2) uses the parent's email only, for login, billing, and weekly summary.
  - If sync or analytics is added: store the minimum (progress records, no free-text, no audio), encrypt in transit and at rest, delete on request, and set a retention limit.
  - Payment through a processor; we never see card numbers.
  - **Open question for counsel:** does a local-only product still count as "collecting"? Under the rule's definition, collection is gathering information from a child by any means, including passive tracking [16 CFR 312.2]. Keeping data on the device should greatly reduce exposure but needs confirmation.
- If this is **only a family project** (not offered commercially), COPPA's "operator" definition (commercial purposes) likely doesn't apply, but good privacy practice still should. See open questions.

### Path to tablets
1. **PWA** on Android tablets and iPads (install from browser). Test touch targets, audio autoplay rules, and storage limits on Safari/iPadOS. I have not verified current iPadOS PWA limits; test early.
2. **Wrapper apps** (e.g., Capacitor or similar) if store presence or reliable offline storage is needed. App-store kids-category rules, review requirements, and fees need a current check before committing. I have not verified them.
3. Design now for touch: big targets, drag-or-tap alternatives, no hover. The same game then works with mouse and touchscreen Chromebooks.

---

## 5. Pricing

### Facts I checked (live sources, December 5, 2026)
| Product | What the source says | Source |
|---|---|---|
| **Mentava** | $500/month after a 14-day free trial; iPad app; reading only today | `research/mentava.md` [M] (official pages, checked Dec 5, 2026; Edulist listing, checked Nov 5, 2026) |
| **Reading Eggs** (reading + math: Reading Eggs, Fast Phonics, Mathseeds) | Monthly **$13.99 USD**; yearly **$167** (shown as $8.33/month), "up to 4 children"; 30-day money-back guarantee; works on desktop and tablets. The page shows an asterisk next to the prices; I did not see the footnote, so taxes/fees are unknown. | https://readingeggs.com/pricing/ (opened Dec 5, 2026) |
| **Khan Academy Kids** | "100% free", ages 2–8, "No ads, no subscriptions", works on iOS, Android, Amazon, **and Chromebooks**. Includes phonics, counting, addition/subtraction, place value, plus social-emotional content. | https://www.khanacademy.org/kids (opened Dec 5, 2026) |
| **Teach Your Monster** | Site headline: "Free Phonics, Reading and Mathematics Games"; run by The Usborne Foundation; desktop, Apple and Android. I did not check for in-app purchases. | https://www.teachyourmonster.org/ (opened Dec 5, 2026) |
| **Hooked on Phonics** | Home page shows no price. Describes a subscription with monthly books/workbooks plus app, up to 3 learners, and one-time kits. **Price omitted** (not verified). | https://www.hookedonphonics.com/ (opened Dec 5, 2026) |

**What this tells us:** free options already exist (Khan Academy Kids, Teach Your Monster), and a mid-priced one (Reading Eggs). So a paid product has to justify itself with what those don't clearly offer: a strict mastery-gated phonics sequence, a firm daily cap, decodable-text reading with parent check-ins, and eventually our own published results. I did not evaluate how strictly the competitors sequence phonics or cap time, so that differentiation is a **hypothesis to check by trying them** (open question).

### Proposed pricing [Design choice, for discussion]
- **Free forever:** placement check, Sound Meadow and Counting Hills (R0–R1, M0–M3), parent controls. Lets any family test the method with zero risk.
- **Full access:** about **$8–10 per month or $60–80 per year per family** (up to 3 children), cancel anytime, no auto-upsells. At $10/month that is **2% of Mentava's $500/month**. At $60/year the annual price is below Reading Eggs's $167/year.
- **Optional:** one-time lifetime price for a single family (value to be set later).
- **Alternative if Seth only wants it for his own kids:** price $0 and skip billing, and revisit if others want it.

**Rationale**
1. Marginal cost per user is low for an offline-first web app (static hosting, no live tutors) [Estimate]. Costs are in content and support, so a low price needs volume.
2. The method is public and "typical" per Mentava's founder [M]; we shouldn't charge tutor prices for it.
3. Families who spend on $500/month tools are not the target; Chromebook-owning families are.
4. Break-even example [Estimate, illustrative]: if cash outlay is $15,000 (see section 6), $15,000 ÷ $60/yr ≈ 250 paid family-years, before payment fees, taxes, and support time.
5. Do not claim results in marketing until we have our own data (section 8).

---

## 6. Rough build plan and cost ranges

> **All numbers below are [Estimates] from general experience, not quotes.** I did not price vendors for this. They are meant to size the project and should be replaced with real quotes before any commitment.

### Assumptions
- **Path A (solo dev + AI help):** Seth or one developer, building with AI coding help; AI-assisted or stock art; Seth or a family member records audio at home with a decent microphone; no paid team.
- **Path B (contractors):** hire a developer, an illustrator/animator, a voice actor/studio, a curriculum reviewer (reading specialist), and a privacy lawyer for review.
- Scope for "MVP" is deliberately small (below).
- Time is calendar time for a person working about 10–15 hrs/week (Path A, part-time) or about full-time.

### Phases

| Phase | Scope | Deliverable |
|---|---|---|
| **0. Proof (2–4 weeks)** | Write the first unit's full content (R1) and a clickable prototype: one first-person blend scene, one math scene, session timer, hard stop. Test on Seth's Chromebook and with 3–5 children. | Go/no-go on feel, performance, and kid response |
| **1. MVP (about 3–5 months full-time, about 8–12 months part-time)** | Placement check; **Reading R0–R4** (letters, blending, CVC, first decodables, digraphs); **Math M0–M5**; hub + 3 regions (Sound Meadow, Wordwood/Shell Shore, Counting Hills/Tenfold Orchard); mastery engine; daily cap and hard stop; parent PIN, time limits, basic report, read-aloud check-in; PWA offline; local-only data. | A usable product for the pilot (section 8) |
| **2. Full v1 (another 3–6 months)** | Reading R5–R10 with decodable library; Math M6–M10; remaining regions; weekly summary; optional parent account and sync; printables; privacy policy; billing | Complete 3–8 path and a launchable product |
| **3. Tablets and extras (ongoing)** | PWA polish for tablets; wrapper apps if needed; optional speech recognition test; optional side strand (shapes, patterns, measurement) | Tablet release |

### Cost ranges [Estimates]
| Item | Path A (solo + AI) | Path B (contractors) |
|---|---|---|
| Development | $0 cash (own time); AI tool subscriptions maybe $20–$200/month | roughly $40k–$120k for MVP→full v1 (depends on rates and scope) |
| Art and animation | $500–$5,000 (AI-assisted/stock/asset packs; needs manual cleanup) | roughly $10k–$40k |
| Audio (phonemes, words, instructions, feedback) | $200–$1,500 (home setup, careful editing) | roughly $2k–$8k (voice talent + studio + editing) |
| Curriculum review (reading specialist, math educator) | $500–$3,000 | $3k–$10k |
| Privacy/legal review (COPPA, terms) | $1k–$3k | $2k–$6k |
| Hosting and domain | about $5–$50/month for static hosting at small scale | same |
| App-store accounts (if wrappers) | check current fees | check current fees |
| **Rough total to launch** | **about $2k–$12k cash plus 8–18 months part-time** | **about $60k–$200k** |

Biggest cost and risk drivers: **content volume** (each unit needs words, texts, audio, and art), **audio quality**, and **review time**. Mentava lists about 120 reading levels and about 2,500 activities for reading alone, and its own activity count has changed over time [M]; that gives a sense of the content scale of a complete reading path. We don't have to match it for MVP. Keep MVP to R0–R4 and M0–M5 and learn from real children first.

---

## 7. Open questions for Seth (most important first)

1. **Purpose:** Is this mainly for your own children, or a product to sell? (This decides pricing, COPPA exposure, legal costs, and how much polish is needed.)
2. **Who is the first child and what age/level?** Knowing one real child's age, current reading/math, and Chromebook model lets us test the prototype early.
3. **How much of your own time can you commit** (hours/week), and do you want a solo + AI path or hiring help?
4. **Budget ceiling** for art, audio, and review. This sets Path A vs. B.
5. **Daily time cap:** is 20 minutes combined (reading + math) the right default, or do you want separate reading and math caps?
6. **Content tone:** should we use classic public-domain material (nursery rhymes, traditional fables) for read-alouds, or only original stories? Who should review all text for the "wholesome, no ideology" rule?
7. **Voice:** who records the audio (you, family member, hired voice actor)? One consistent voice matters.
8. **Competitor check:** are you willing to try Khan Academy Kids, Teach Your Monster, and Reading Eggs for a few days so we can see where a stricter, capped, mastery-gated game would actually be different?
9. **Math scope:** is stopping at place value to 1,000 (M10) right for v1, or do you want multiplication facts included?
10. **Name and look:** keep "Lanternvale" and a calm storybook look, or something else?

---

## 8. How to test whether it works

**Goal:** learn if children make real gains, and publish plain numbers. Mentava has no published independent study or standardized-test data [M]; the contrast is our selling point.

### Measures
- **Reading, free standardized-style measures:** DIBELS 8th Edition (University of Oregon) has Kindergarten–Grade 3 benchmark materials and scoring booklets for download, and includes Letter Naming Fluency, Phoneme Segmentation Fluency, Nonsense Word Fluency, Word Reading Fluency, and Oral Reading Fluency [dibels.uoregon.edu and /materials/dibels, opened Dec 5, 2026]. **Caution:** the download page says materials are made available to educational entities (schools, districts) for internal educational use, may not be sold, and "no rights to modify … or use of the trademark" are granted. Whether a parent or a startup can use them for a pilot is unclear. **Check the terms or ask the University of Oregon before using them in a published study.**
- **Own decoding checks (fully ours):** lists of real and nonsense words built only from patterns taught by each unit (e.g., CVC list after R2, digraph list after R4), timed for words correct per minute and scored for accuracy. Plus a letter-sound check and a blending check.
- **Math checks (own items):** quantity recognition 1–5, counting objects to 20, numeral ID, set comparison, add/subtract within 10 with objects, then fact fluency (correct per minute) at the right levels.
- **Report both types.** Kim et al. (2021) found app effects were larger on researcher-made tests than on standardized tests, and larger on constrained skills than unconstrained skills [LS]. So publish both, and don't overclaim from our own tests.

### Design (simple, in order of effort)
1. **Pilot (Phase 1 end):** 10–20 children, ages 4–7. Pre-test, then retest after 4, 8, and 12 weeks of use. Record minutes used, units passed, gate fail counts, and parent notes. Test by a person other than the parent when possible.
2. **Comparison (stronger):** a waitlist group that does the same tests but starts later, or a comparison to an off-app routine (e.g., a parent using a public phonics book). Mentava's founder himself says a good phonics book plus a willing parent can get similar results [M], so this is the honest comparison.
3. **Pre-register what we'll report** (to avoid Mentava-style storytelling): share of starters who finish each unit, median hours per unit, drop-off points, average gain on each measure. Include children who quit. Mentava lists no completion rates [M].
4. **Include "did not work" cases:** for who it fails (not ready, too young), and what the readiness check predicted.

### Product health checks (always on)
- Gate pass rate per unit (if below target, the unit is too hard or poorly written).
- First-try accuracy on teach items (LS: obtain a high success rate).
- Time-to-stop adherence, and how many sessions end at the hard stop vs. finish early.
- No metrics that reward more screen time.

### What we will not claim
No "reads at a 2nd-grade level in N months," no "years ahead" claims, until our own measured data supports a specific, narrow statement [M: Mentava's claims are company-reported only].

---

## Key sources (short)

**From the research files**
- `research/mentava.md` — Mentava pricing ($500/month, 14-day trial), curriculum shape (~120 levels), readiness check, Basics path, company-only outcome claims, founder says method is "typical, extremely structured phonics."
- `research/learning-science.md` — NRP (2000); WWC *Foundational Skills* (Foorman et al., 2016); WWC *Teaching Math to Young Children* (Frye et al., 2013); Ehri (2014, 2020); Cheatham & Allor (2012); Rosenshine (2012); Kulik et al. (1990); Stockard et al. (2018); Cepeda et al. (2006); Dunlosky et al. (2013); Fuchs et al. (2013); NMAP (2008); Baroody (2006); Kim et al. (2021); Hirsh-Pasek et al. (2015); AAP (2016, 2025).

**Opened for this document (December 5, 2026)**
- Reading Eggs pricing: https://readingeggs.com/pricing/
- Khan Academy Kids: https://www.khanacademy.org/kids
- Teach Your Monster: https://www.teachyourmonster.org/
- Hooked on Phonics (no price shown, omitted): https://www.hookedonphonics.com/
- DIBELS 8th Edition: https://dibels.uoregon.edu/ and https://dibels.uoregon.edu/materials/dibels
- COPPA Rule definitions (16 CFR 312.2): https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312/section-312.2
- COPPA amendments (effective June 23, 2025; compliance April 22, 2026): https://www.federalregister.gov/documents/full_text/html/2025/04/22/2025-05904.html ; https://www.finnegan.com/en/insights/articles/coppas-amended-rule-is-now-in-full-effect-what-operators-need-to-know.html

## Not verified (so not stated as fact)
Chrome speech-recognition data handling; iPadOS PWA limits; app-store kids-category rules and fees; Hooked on Phonics price; competitors' strictness on phonics sequence and time caps; all cost and time ranges (estimates); mastery thresholds (design defaults).
