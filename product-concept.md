# Product concept (revision 4): a low-cost 3D phonics + early math game, home first

**Working title:** "Lanternvale" (placeholder)
**Date:** Saturday, December 5, 2026 (America/Denver)
**Status:** Concept only. No code. Previous version saved as `product-concept-v1.md`.
**Companion file:** [`level-map.md`](level-map.md) — 250 small levels, one skill each, with mastery checks and review rules. This file does not repeat the level list.

**Labels:** **[Evidence]** = from `research/learning-science.md` (**[LS]**), `research/mentava.md` (**[M]**) or a source I opened for this revision (dated). **[Design choice]** = my proposal. **[Estimate]** = rough guess with stated assumptions. **[Judgment]** = my opinion where no hard number exists.

## Changelog (v3 → v4)
- **Seth, December 5, 2026:** He does not recall using a Chromebook and wants the game on a tablet (iPad or Android). He also asked to make it backwards compatible, then said not to worry about the oldest devices or a 2D fallback.
- **Target is now tablets:** one web build (three.js, WebGL 2) for Safari on iPadOS and Chrome on Android tablets. A laptop or Chromebook browser is a secondary check only, as a bonus that should still work.
- **Support floor (kept short):** WebGL 2-capable iPads and Android tablets, plus a low-graphics mode for slower ones. Devices below the floor get a friendly "not supported" screen. There is no 2D or still-scene fallback; learning on those devices is out of scope.
- Prototype milestone **M1** is now "scene runs smoothly on Seth's tablet." The Chromebook open question is dropped; the first question is which tablet (make, model, year, iPadOS or Android version).

## Changelog (v2 → v3)
- **Seth, December 5, 2026:** "I'd rather start with alphabet and number recognition." **Alphabet first is now the default path:** all 26 letters (shapes, names and sounds together, upper and lower case) and numerals 0–10 matched to quantities come first, before any blending or counting-strategy work.
- Sounds stay paired with names in every letter level (evidence: sounds drive decoding). The file notes honestly that research favors starting blending earlier; a parent setting, "Blend after six letters," keeps that optional path.
- `level-map.md` was regenerated and renumbered (250 levels). The prototype's first tasks are now letter-recognition-with-sound ("find the letter that says /s/") and numeral-to-quantity matching to 10, not blending "sat" or count-out.

## Changelog (v1 → v2)
- **Seth's answers applied:** own kids first, sell later; **3D first-person world** in the browser on a Chromebook; **built by Seth's bots on a low budget**; first child is **about 4** (not under 4).
- **Curriculum:** replaced the 11+11 unit outline with a detailed level map (`level-map.md`). Opens with **letter recognition (names + sounds, both cases)** and **numeral recognition 0–10 matched to quantities**; then blending, phonics patterns, counting to 20, partners, and **addition and subtraction within 10**. Placement can skip ahead or step down.
- **New:** engine comparison (three.js, Babylon.js, PlayCanvas, Godot, Unity) with measured sizes and a recommendation (**three.js**), performance budgets for low-end Chromebooks, and a motion-comfort design for small children.
- **New:** session length for ages 2–5 based on AAP guidance; parent co-play; where evidence for a 4-year-old is thin.
- **New:** a concrete first prototype (one 3D scene, one letter-sound task, one numeral-matching task) with milestones M1–M5, timeline and cost.
- **Changed:** "2D overworld + illustrated scenes" → true 3D; COPPA-ready design for later sale (data on device, no accounts, no third-party SDKs). Pricing section shortened (price $0 for home use). Open questions rewritten; answered ones removed.
- **Correction to LS:** the research file dates the new AAP policy "2025"; the published version is *Pediatrics* **2026**, 157(2): e2025075320 (online January 20, 2026) [AAP; HealthyChildren; opened Dec 5, 2026].

---

## 1. The idea in six lines
1. A calm, low-poly 3D village and countryside the child walks through by **tapping where to go**. No keyboard needed.
2. Each lesson is a short, quiet **task scene** at a fixed viewpoint: a door, a bridge, a fruit cart. Voice-guided, big targets, forgiving input.
3. A fixed order of **250 small levels**, with mastery gates and spaced review. Exploring never skips teaching.
4. A **hard stop** after a short daily session. No loot boxes, streaks, ads, chat or purchases.
5. Runs in the browser on an **iPad or Android tablet**; data stays on the device; a parent sits with the child at first.
6. Built by Seth's bots, with Seth as product owner, voice, tester and approver.

**Why the method is safe to copy:** Mentava's founder calls its curriculum "typical, extremely structured phonics" and says a skilled parent with a good phonics book can get similar results; Mentava's edge is motivation, not secret method [M]. Mentava has no published independent outcomes [M]. We copy the public logic, not the claims.

---

## 2. Curriculum for a 4-year-old (summary; details in `level-map.md`)

### Starting point and placement
- **Default path: alphabet and number recognition first**, as Seth asked on December 5, 2026. Reading opens with **R001–R026** (Lantern Village): all 26 letters in small sets, names + sounds + upper/lower case. Blending starts only after the 26-letter gate. Math opens with **M001–M016** (Numeral Hills): numerals 0–10 matched to quantities. One-to-one counting, comparing and later strategies start after that, on Count Trail (M017–M026).
- **Placement check (parent present, about 5–10 minutes) [Design choice]:**
  - **Step down:** a child who cannot hear rhyme, first sounds, or tell same from different words starts in the **Listening Meadow (RP01–RP11)**: no letters, only listening.
  - **Start:** a child who knows few letters or numerals starts at R001 / M001.
  - **Step up:** a child who passes a region's gate skips it; skipped levels return in spaced review at Box 2. A child who already knows all 26 letters starts at **Blending Bridge (R027)**. A child who already matches numerals 0–10 starts at **Count Trail (M017)**. A child already blending CVC or adding within 10 can start later still.
  - Reading and math placement are independent.
- **Sounds stay paired with names [Evidence].** Alphabet knowledge and phonological awareness both predicted later decoding in the National Early Literacy Panel review (r = .50 and .40) [NELP 2008]. Piasta & Wagner's meta-analysis (63 studies) found letter-sound teaching reliably raises sound knowledge, and **minimal transfer from alphabet instruction alone to phonological, reading or spelling skills** [Piasta & Wagner 2010]. Sounds are what drive decoding, so every letter level teaches the sound with the name and shape.
- **Sequencing note [Evidence]:** research favors starting blending earlier than this default. WWC Rec 2 says that once children know a few consonant and vowel sounds, they can begin blending letters into simple words [LS]. This product respects Seth's choice and still holds blending until all 26 letters are known. **[Design choice]** A parent setting, "Blend after six letters," can open Blending Bridge after the six-letter checkpoint (R008, s a t p i n). That optional path is closer to the evidence; it is not the default.
- **Differences from Mentava:** Mentava teaches sounds, not letter names, lowercase first [M]. We teach names and sounds together, both cases, and finish the alphabet before blending, at Seth's request. We also include math; Mentava does not sell math today [M].

### Age-appropriate evidence, and where it is thin
- **Strong or moderate [Evidence, LS]:** PA with letters (NRP; d = 0.67 vs 0.38); systematic phonics (WWC Rec 3, strong); math progression from subitizing to counting to comparing to numerals to basic operations (WWC math Rec 1, moderate, ages 3–6).
- **Thinner for a 4-year-old:**
  - The NRP PA preschool figure (d = 2.37) rests on only two comparisons and is less reliable [LS].
  - A 2025 meta-analysis of combined language-and-code preschool interventions (29 RCTs, 9,333 at-risk children aged 4–6) found small effects: code g = 0.23, language g = 0.11 [Cusiter et al., PMC12208012; opened Dec 5, 2026]. It does not cover children under 4.
  - Kim et al. (2021): app effects were larger in preschool but mostly on researcher-made tests and constrained skills [LS].
  - Mastery-learning effects come mostly from older students [LS].
  - So the level map is a **hypothesis built on strong general principles**. We will measure it (section 10).
- **Not reading text.** The child never has to read instructions. All prompts are recorded voice. Letters and words are the *content*, not the interface.

### Session length for a 4-year-old
- **AAP 2016 [Evidence, LS]:** ages 2–5, about 1 hour per day of high-quality programming, co-viewed; avoid fast-paced programs and distracting content; no screens during meals or the hour before bed.
- **AAP 2026 policy [Evidence, opened Dec 5, 2026]:** says time limits "might range from <1 hour/d for toddlers and preschoolers", with content quality and protecting sleep, play and reading most important; notes effects of educational apps are **strengthened by joint media engagement** (viewing together, teaching); lists "frequent rewards for play" and endless or autoplay design as lower-quality patterns; suggests a shared family device rather than a personal tablet. **AAP gives no per-session minutes.**
- **Default [Design choice]: 10 minutes a day, parent range 5–15 minutes, hard stop.** That is about one-sixth of a one-hour daily budget, leaving room for all other screen use. It splits roughly as: 1 minute walk and warm-up, 4 minutes reading level, 4 minutes math level, 1 minute reward and goodbye (a full example is in section 3). For comparison, Mentava says most families use about 15–30 minutes a day, starting around age 3½–5 [M]; we run shorter because a 3D game is more stimulating than a lesson screen and the child is 4.
- **Never more than one session a day by default**, no play within an hour of bedtime (parent-set quiet hours) [AAP].

### Parent co-play (first-class feature) [Evidence: AAP 2016 and 2026; Hirsh-Pasek et al., LS]
- For the first sessions of each region, **the parent must be present**. The app asks the parent to tap a button to start ("I'm here").
- A small **grown-up line** under each task ("Ask: how many do you see?") is shown only in co-play mode.
- A **read-aloud check-in** after story levels: parent taps *smooth*, *some help*, *a lot of help*. This replaces unreliable speech recognition.
- Shared device: designed for a family tablet, no personal child account.

---

## 3. Game design

### World and regions (see `level-map.md`, section 3, for all regions and gates)
One region per phase: reading regions (Listening Meadow, Lantern Village, Blending Bridge, Lantern Hill, Word Family Woods, Shell Shore, Blend Bay, Silent-e Summit, Vowel-Team Valley) and math regions (Numeral Hills, Count Trail, Teen Town, Ten-Frame Orchard, Join Junction, Take-Away Trail, Add Summit, Subtraction Cove, Missing-Piece Mountain, Story Meadow, Quickdraw Camp). Tone: warm, wholesome, calm; animals and villagers; no combat, no scary content, no politics, no religion.

### Controls (4-year-old; touch-first on a tablet) [Design choice]
- **Tap the ground to walk there.** The character glides to the point and stops. **No WASD, no joystick, no keyboard.** A mouse click still works on a laptop as a bonus.
- **Big targets:** a design target of about 72–88 CSS pixels (with generous invisible padding), well above common 48-pixel touch floors. Tapping near the target counts.
- **Forgiving input:** a tap on any answer object works on press-and-release inside the padding; accidental double taps ignored; **no time limits** inside a task; one gentle repeat of the voice prompt after 8 seconds of no input; never a failure sound.
- **Voice-guided:** every instruction is recorded human voice. A **replay button** (ear icon) is always visible. No text is required to play.
- **Avoid accidental system gestures [Design choice, with known browser limits]:** lock the canvas to the visual viewport; use `touch-action` so pinch-zoom does not steal the lesson; set `overscroll-behavior: none` to reduce pull-to-refresh; keep tappable UI away from the left and right screen edges (iPad edge swipe-back; Android back gesture). A viewport `user-scalable=no` hint may help but Safari has sometimes ignored it, so do not rely on it alone. Ask the parent to turn on **Guided Access** on iPad (Settings → Accessibility → Guided Access; locks the device to one app) or **app pinning** on Android [Apple Support, https://support.apple.com/en-us/111795; Android Help, https://support.google.com/android/answer/9455138; both opened Dec 5, 2026]. Those are OS features, not something the web app can enforce.
- **Audio unlock:** browsers, and iOS/iPadOS Safari especially, block sound until a user gesture. Start or `resume()` the audio context **inside** the first tap (the parent's "I'm here" button), not later in a timeout or effect [MDN Web Audio best practices and autoplay guide; Apple's archived iOS media note that `play()` is inactive until the user starts playback; opened Dec 5, 2026].

### Motion comfort for small children [Evidence + design choice]
- **Sources:** Game Accessibility Guidelines warn that head bob, weapon bob, motion blur, camera shake or tilt, and moving the view without the player's input can make people sick and recommend options to disable them [gameaccessibilityguidelines.com; opened Dec 5, 2026]. Xbox Accessibility Guideline 117 advises avoiding or disabling camera shake and bobbing, avoiding automatic camera changes, adjustable field of view, and a first- or third-person choice [docs.xbox.com; opened Dec 5, 2026]. These are adult-oriented guides; **I found no child-specific evidence**, so we are deliberately conservative.
- **Design rules [Design choice]:**
  - **No head bob, no camera shake, no motion blur, no camera tilt, no automatic camera movement** except the walk to the tapped point.
  - **Fixed eye height; horizon always level.**
  - **Slow, constant walking speed** (start around 1.2 m/s at 1.0 m eye height; tune with Seth's child). Gentle start and stop only.
  - **Slow capped turn rate** (start around 45° per second), or **snap-turn with a quick fade** as a parent option.
  - **Tap-to-walk keeps the child in control** of when motion happens; a large stop icon halts instantly.
  - **Task scenes are still:** at a task the camera does not move at all.
  - **Parent comfort settings:** field of view (default moderate, adjustable), third-person view option, "hop" mode (short fade between points instead of walking), and **Still mode** (no walking at all: the world is a set of still viewpoints the child taps between).
  - **A first sign of discomfort** (child rubs eyes, says tummy hurts) is a parent cue: the guide card says stop and switch to Still mode.
- **Test in M2** with Seth's child and watch for comfort (checklist in section 8).

### First-person task scenes (quiet, focused) [LS rule 11]
- Walking to a landmark enters a **task scene**: camera locked, one task, a few large answer objects, no other tappable thing, no competing animation, no music during the item. Recorded voice states the task. Immediate model-then-retry on errors, no red X [LS rule 4].
- Pictures never cue a word to read [LS rule 7]. Reading tasks are voice + letters; math tasks are voice + objects.
- Examples: **Sound Stones** (which stone says /s/?); **Letter Door** (tap the letter that matches the name or the sound); later **Blend Door** (slide through s-a-t to blend, after the alphabet gate); **Number Cart** (tap the numeral that matches a set of apples, 0–10); later **Apple Cart** (count out N) and **Ten-Frame Crate** (partners).

### Exploration without skipping the teaching [LS rule 1, 5]
- A glowing **lantern trail** leads to today's levels, in order. Free roaming is open only after the day's levels and only in the time left.
- Locked regions are visible but closed. Gates open only by passing the mastery gate. No skip button; a failed gate means re-teaching and retry the next day.
- Nothing taught is reachable by exploring. Roaming offers only cosmetics, animals to see, and review of finished stories.

### Rewards that do not hook (hard rules) [LS; AAP 2026]
- One fixed reward per completed session (e.g., a new lantern lit, a new animal in the village). **Never random.** Never during an item.
- **Forbidden:** loot boxes, random rewards, streak counters or "don't lose your streak", daily login bonuses, countdown timers, spendable coins, ads, in-app purchases visible to the child, chat or social features, notifications to the child, autoplay of the next level.
- Neutral goodbye: "All done for today. See you tomorrow."

### Session cap and hard stop [Design choice]
- Default 10 minutes (5–15). The current item finishes, then a calm goodbye scene, then the app locks until the next day. Only the parent PIN can add time (logged).

### One full session (10-minute default)
| Time | What happens |
|---|---|
| 0:00 | Parent taps "I'm here." Child taps to walk along the lantern trail to the first landmark (about 1 minute). |
| 1:00 | **Review warm-up (about 2 minutes):** 4–6 due items from the review boxes (e.g., two letter sounds, one word, two counting or numeral items). |
| 3:00 | **Reading level (about 3–4 minutes), early example R002 "Find s, a, t by sound and by name":** voice says /sss/; child taps the letter s (three large letter stones). Later sessions, after R026, look like a blending level. |
| 7:00 | **Math level (about 3 minutes), early example M011 "Match numerals and sets 0–10":** a cart shows 7 apples in a ten-frame; child taps the numeral 7. Later sessions, after M016, include counting and comparing. |
| 10:00 | **Reward and goodbye:** one new lantern lights; the guide says goodbye; the app locks. Parent sees a short note ("Today: R002, M011; new skills 2; reviews 5/6 correct"). |
Because a typical level may take 2–3 sessions to pass, one session often does part of a level (see pacing in `level-map.md`).

---

## 4. Engine, devices, and a short support floor

**Target [Seth, December 5, 2026]:** one web build for **Safari on iPadOS** and **Chrome on Android tablets**. Test first on Seth's actual tablet (M1). A laptop or Chromebook browser is a **secondary check only** — a bonus that should still work, not a design target.

### Engine (unchanged pick): **three.js**, plain `WebGLRenderer`, TypeScript, Vite **[Judgment]**
Current three.js (**r187 / 0.187.0**, MIT) is WebGL 2 only. WebGL 1 support was **removed in r163** (released March 29, 2024; PR #27836; Migration Guide: "`WebGLRenderer` no longer supports WebGL 1"). It had been deprecated since r153. We will not pin an old three.js just to get WebGL 1 back. `WebGPURenderer` can fall back to WebGL 2, but WebGPU is not the baseline: it needs iPadOS 26+ in Safari, and ChromeOS/Android support varies [three.js manual; caniuse WebGPU; Chrome WebGPU overview; opened Dec 5, 2026].

The size and tooling comparison from revision 2 still holds (three.js ~0.20 MB gzip vs larger Babylon, PlayCanvas, Godot, and Unity web builds). three.js stays the pick because it is small, code-only (good for bots), and MIT. Babylon.js remains the runner-up.

### WebGL 2 support [Evidence, opened Dec 5, 2026]
- **Safari on iPad:** WebGL 2 is on by default from **Safari / iPadOS 15** (September 2021). On iPadOS 12–14.8 it existed only behind an experimental flag; earlier versions did not support it [caniuse.com/webgl2; WebKit, "New WebKit Features in Safari 15"]. iPadOS 15 runs on iPads back to the **iPad (5th generation, 2017, A9)** and, as its last major version, the iPad Air 2 and iPad mini 4 [Apple / iPadOS 15 device lists]. **Caveat:** WebKit bug 228904 reported WebGL 2 failing on **A8** devices (iPad Air 2, iPad mini 4) even on iPadOS 15; treat those as likely below the floor unless a real device proves otherwise.
- **Chrome on Android:** WebGL 2 shipped in **Chrome for Android 58** (April 2017) [web-features explorer]. It needs a GPU with **OpenGL ES 3.0**. Android has allowed ES 3.0 since Android 4.3, but only if the manufacturer shipped it [Android OpenGL ES docs]. **Current Chrome itself requires Android 10 or later** [Google Chrome Help and Chrome Enterprise system requirements, opened Dec 5, 2026; Chrome 139, August 2025, dropped Android 8–9]. So a maintained Chrome-on-Android install implies Android 10+.
- **The real gate is a successful `webgl2` context**, not the OS version alone. Probe at startup.

### Support floor, low-graphics mode, and "not supported" **[Design choice, kept short]**
- **3D is supported when** the browser can create a WebGL 2 context and hold about **30 fps** in low-graphics mode. Planned floor: **iPadOS 15+** on typically **A9 and newer** iPads (iPad 5th generation, 2017, and later; Air 3+, mini 5+, all Pro), and **Android 10+** with current Chrome (or Samsung Internet) plus an ES 3.0 GPU. Plan the low-graphics path for about **2 GB RAM** (the iPad 5th/6th generation figure).
- **Low-graphics mode** (auto if frame rate dips, RAM looks tight, or pixel ratio is high): cap device pixel ratio at 1, internal height about 540–720 px, fewer visible objects, baked or vertex lighting only, no shadows, no post-processing, pause rendering when the scene is still. The parent can also force it.
- **Below the floor:** a friendly, parent-readable **"not supported"** screen (what device we need: a WebGL 2 tablet, iPadOS 15+ or Android 10+ with Chrome). **No 2D or still-scene fallback** — Seth asked not to build that.
- **Build target:** do **not** use Vite's current default `build.target` of `'baseline-widely-available'`, which is `'safari16.4'` / `'ios16.4'` and would leave out iPadOS 15 [Vite build options, opened Dec 5, 2026]. Set it explicitly, for example `['es2020', 'safari15', 'ios15', 'chrome87']`. Confirm the bundled three.js r187 output still type-checks against that list.
- **Test list:** (1) Seth's tablet — the M1 device; (2) an older base iPad, ideally 5th–7th generation, if we can borrow one; (3) a budget Android 10+ tablet with about 2–3 GB RAM; (4) **bonus:** one laptop or Chromebook browser, after M1 passes on the tablet. I have not benchmarked frame rates on any of these; M1 measures them.

### Performance budgets for older or lower-end tablets **[Design choice, starting values to tune on Seth's tablet]**
Community rules of thumb for low-end mobile are about 50–100 draw calls and ≤100 k triangles [Vokint's StudyLog, Aug 26, 2025: a community blog, not official]. Tablets often have a high pixel ratio, so capping it matters. These numbers are a starting point:

| Budget | Target | Hard cap |
|---|---|---|
| Frame rate | **60 fps** typical, **30 fps floor** on Seth's tablet and in low-graphics mode (render on demand when still) | below 30 fps in low-graphics mode = fail M1 on that device, or treat it as below the floor |
| Draw calls per frame | ≤ 40 | ≤ 80 |
| Visible triangles | ≤ 40 k | ≤ 80 k |
| Textures | 1 shared atlas per scene, ≤ 1024×1024; ≤ 8 textures; ≤ 48 MB | no texture over 2048 |
| Lighting | **Baked lighting**; no real-time shadows; blob shadow quads only in the high path | no real-time shadow maps |
| Materials | Basic / Lambert only; no PBR | no post-processing |
| Render size | pixel ratio capped at 1 on low-end (1.5 max otherwise); internal height ≤ 720 px; adaptive if fps drops | |
| Art style | **Low-poly, flat/vertex-color, soft palette**; instancing for repeated props | |
| Load | first scene **≤ 8 MB** total transfer; later regions lazy-loaded | ≤ 15 MB |
| Memory | sized for a ~2 GB tablet in low-graphics mode; dispose regions when leaving | |

Measure with `renderer.info` on every scene; fail the build on a budget break.

---

## 5. Tech, data and privacy (home first, COPPA-ready for sale)

- **Stack:** TypeScript, Vite, three.js; content (levels, items, word lists, audio IDs) as data files; **mastery/review engine as a separate tested module** (the part that matters most); the 3D world is a skin on it. See section 4 for the Vite `build.target`.
- **Install and offline (PWA).** Parents can **Add to Home Screen**. Service worker caches assets per region. **iPadOS vs Android differs, and we should not over-promise offline:**
  - **iPadOS / WebKit (Safari 17+, iPadOS 17+) [Evidence, WebKit, Aug 10, 2023]:** origin quota is up to 60% of disk in Safari or a Home Screen web app (that is a ceiling, not a guarantee). Data can still be evicted under storage pressure or when the overall quota (up to 80% of disk) is hit. A Home Screen web app is **isolated** from the Safari tab (separate IndexedDB and caches). It is **exempt from Safari's seven-day inactivity deletion** of script-writable storage; a Safari *tab* is not. Request `navigator.storage.persist()` and handle `QuotaExceededError`. Test that progress survives a week of not opening the Safari tab, and a device storage warning.
  - **Android Chrome:** installed PWAs are generally more durable than a loose tab, but I did not find a single official "will never evict" guarantee comparable to WebKit's Home Screen note. Use the same persist request and export/backup in the grown-up door.
- **Data on the device only** (IndexedDB). **No accounts, no logins, no child name** (a nickname or avatar only), **no analytics, no ads, no third-party scripts, fonts or CDNs that log visitors** (self-host everything). A parent can **export or delete** progress from the grown-up door.
- **COPPA [Evidence, opened Dec 5, 2026]:** amended FTC COPPA Rule effective June 23, 2025; main compliance date April 22, 2026, now passed [Federal Register Apr 22, 2025; Finnegan May 15, 2026]. "Personal information" includes persistent identifiers (cookies, IP addresses, device IDs), **audio files containing a child's voice**, and voiceprints [16 CFR 312.2, eCFR]. The rule covers **operators of commercial** sites or services directed to children. **Home use is not commercial**, but building this way from day one means **selling later needs mostly a privacy policy and counsel's review, not a rebuild.** Not legal advice; ask a lawyer before any sale. **Open legal question:** whether a product that keeps all data on the device still "collects" under the rule.
- **Audio:** **recorded human voice** for letter sounds, words, instructions and feedback. Letter sounds must be pure (no extra vowel) so blending works; one or two consistent voices; audio sprites per region. **Text-to-speech is fine for placeholders, not for letter sounds [Judgment].** Unlock audio on the first tap (section 3).
- **Speech recognition:** treat as **optional and later**. Young children's speech is hard for recognizers (per Seth's note; I have not tested it). The parent read-aloud check-in covers v1. I have **not verified how Chrome or Safari speech recognition handles audio**; check before ever using it, because a child's voice is personal information under COPPA.
- **Native wrappers later (not for the prototype).** A later Capacitor (or similar) wrapper can put the same web app in the App Store and Play Store if Seth wants to sell it. That is Phase E, not M1. **Kids-category rules apply then, and I have not walked a submission:** Apple's Kids category needs an age band (including 5 and under), parental gates for purchases and external links, and no third-party transmission of a child's personal or device information without explicit parent consent [developer.apple.com/kids, opened Dec 5, 2026]. Google Play requires a declared child audience and compliance with Families Policy Requirements (child-appropriate content, no unapproved SDKs, tight data rules) [Play Console Help, opened Dec 5, 2026]. Account, review, and fee details need a current check before committing.

---

## 6. Parent controls and progress reports (short)
- **PIN-protected grown-up door:** daily limit (default 10 min, 5–15), quiet hours, tracks on/off, co-play prompts, comfort settings (FOV, still mode, third-person, hop, low-graphics), sound on/off, export/delete. A short parent tip should explain iPad Guided Access and Android app pinning (section 3).
- **Reports:** today's levels and accuracy; map of regions and levels (not started / learning / passed / needs review); "stuck" flag after 3 failed gates; neutral language, no streaks; weekly summary (local, no email in v1); printables later.
- **Honest framing in the app:** this is a short daily practice. It does not replace read-alouds, conversation, play, handwriting, or sleep [LS rule 15].

---

## 7. Pricing (home first)
- **For Seth's children: $0.** Revisit only if Seth decides to sell.
- **Facts I verified Dec 5, 2026:** Mentava **$500/month** after a 14-day trial [M]. Reading Eggs **$13.99/month or $167/year**, up to 4 children (readingeggs.com/pricing; asterisk on prices not resolved). Khan Academy Kids **free**, ages 2–8, no ads, works on Chromebooks (khanacademy.org/kids). Teach Your Monster describes its games as free (teachyourmonster.org; in-app purchases not checked). Hooked on Phonics: no price shown; omitted.
- **If sold later [Design choice]:** a free tier (placement check and the first regions), then roughly $8–10/month or $60–80/year per family; at $10/month that is 2% of Mentava. Free options already exist, so a paid version must prove its difference (strict mastery gates, hard session cap, 3D game, our own measured results). Decide after the pilot.

---

## 8. First prototype: one 3D scene, one letter-sound task, one numeral-matching task

**Goal:** prove that (a) a 3D scene runs smoothly on Seth's tablet, (b) a 4-year-old can walk by tapping and follow voice prompts (audio unlocks on that first tap), and (c) letter-recognition-with-sound and numeral-to-quantity matching hold attention without confusion. Not a product; no gates, accounts or reports.

**Scene [Design choice]:** "Lantern Village green": a small low-poly clearing with a few cottages, a tree, a path, a **Letter Door** in one cottage (three large letter stones: s, a, t) and a **Number Cart** with patterned groups of apples and numeral tiles 0–10. One lantern guide (a friendly firefly or owl) gives voice directions.

**Task A — letter recognition with sound (from R001–R002):** three large letter stones, S/s, A/a, T/t. Voice: "This is S. It says /sss/." Then: **"Find the letter that says /s/."** Child taps s (three choices). Follow-ups: "Find the letter T" (name) and "Find the one that says /t/" (sound); match upper S to lower s. No blending, no sliding sounds into a word. **Task B — numeral-to-quantity matching to 10 (from M001–M011):** a cart shows a structured set or ten-frame of apples (from 0 to 10). Voice: "How many? Tap the number." Child taps the matching numeral. The other way: voice shows a numeral, "Find this many," and the child taps the matching group. No "give me 7" count-out and no count-on strategies yet.

**What the prototype is not:** no regions, no placement, no review engine, no data saving beyond a simple local log for the test.

### Milestones
| # | Milestone | Done when | Estimated effort (bots' working time, with Seth's review) |
|---|---|---|---|
| **M1** | Scene runs smoothly on Seth's tablet | Scene loads in the budget (first load ≤ 8 MB) in Safari on iPadOS or Chrome on Android, as appropriate; **≥ 30 fps always, 60 fps typical** on Seth's tablet (use low-graphics mode if needed); draw calls and triangles under the budget; fps log saved; WebGL 2 probe and the "not supported" screen can be stubbed | 3–5 days |
| **M2** | Tap-to-walk + voice prompts | Child-height camera glides to a tapped ground point at the slow speed; no bob or shake; stop button; replay button; **Still mode** works; placeholder voice lines play | 3–5 days |
| **M3** | Letter-recognition-with-sound task | Letter stones and Letter Door work with Seth's recorded names and pure sounds; "find the letter that says /s/"; model-then-retry; no keyboard, no blending | 3–5 days |
| **M4** | Numeral-to-quantity task | Number Cart works for 0–10: set → numeral and numeral → set, using structured groups or a ten-frame; no count-out-N yet | 3–5 days |
| **M5** | Seth's child test | 10-minute session with Seth present; checklist below filled in; decisions recorded | 1 week (includes scheduling) |

**Estimated timeline [Estimate]:** about **4–6 weeks calendar** if Seth reviews a few hours a week and can record voice early (assumes bots do the building and work in series; faster if tasks run in parallel). Slippage risks: tablet performance (M1), iOS audio unlock, voice recording quality (M3), asset conversion.

### Bot roles (the bots do the building)
- **Coordinator (Grok Bot):** keeps the plan, runs the checklist, talks to Seth.
- **Build bot(s):** write the code in one repo, per milestone, with tests and a budget check; **no code is written until Seth approves the prototype plan**.
- **Review bot:** checks each milestone against its "done when", the budgets, the "no-addiction rules", and the word-list rule (only taught letters).
- **Seth:** product owner, voice recordings, device tester, approves each milestone and anything published or purchased.

### Cost estimate **[Estimate]; none of these are quotes**
| Item | Cost | Basis |
|---|---|---|
| Hosting | **$0** | Cloudflare Pages free plan: up to 20,000 files per site, 25 MiB per file [Cloudflare Pages limits doc, updated Nov 28, 2026]. GitHub Pages is the alternative: 1 GB site, soft 100 GB/month bandwidth [GitHub docs, via search summary]. For home testing, a local file server needs no host at all. |
| Domain (optional) | about $10–20 per year | typical; not checked |
| 3D assets | **$0** if CC0 | **Kenney** says all game assets on its asset pages are public domain (CC0), no attribution required; its **Nature Kit** page shows "CC0 License, 330 assets" [kenney.nl/support; /assets/nature-kit]. **Quaternius** says each kit is CC0 or QAL (QAL forbids direct resale); **Simple Nature** and **Stylized Nature MegaKit** pages show CC0 [quaternius.com/faq and pack pages]. Quaternius's Simple Nature lists FBX, OBJ and Blend formats, so models would need converting to glTF (a free tool such as Blender can do this; I have not verified current steps). All pages opened Dec 5, 2026. **Process:** before using any pack, save its URL, date and license text in the repo; re-check the license on the pack's own page; prefer CC0 over QAL if selling later. |
| Voice | **$0** if Seth or family records; a USB microphone about $0–$60 if needed | letter sounds must be pure and consistent |
| TTS | $0–low | placeholders only; not for letter sounds |
| Bot / AI usage | **unknown**; depends on Seth's plan; **rough guess $0–$100 beyond existing subscriptions** for the prototype | I cannot see Seth's plan or rates |
| **Prototype total** | **about $0–$200 cash, plus Seth's time** | |

### Seth's child test checklist (M5)
Observer ticks each after a 10-minute session, parent beside the child:
- [ ] Child tapped to walk without help within the first minute.
- [ ] No sign of discomfort (rubbing eyes, tummy hurts, wanting to stop early); if yes, repeat in Still mode.
- [ ] Child understood each voice prompt without reading (note any that needed repeating).
- [ ] Letter stones: child found the letter that says /s/; found T by name; matched upper to lower (with or without help). No blending was required.
- [ ] Number cart: child matched a set of apples (including one set above 5 and one of 10) to the right numeral, and matched a numeral to a set.
- [ ] Targets: any missed taps or frustrating spots (list).
- [ ] Child stayed on task during tasks (not wandering or tapping decorations).
- [ ] Child stopped at the hard stop without distress.
- [ ] Child asked to play again tomorrow (positive) or showed "one more" demands (watch for hook-like behavior).
- [ ] Any scary or confusing content (list).
- [ ] fps and load time on Seth's tablet (from the log); note iPad or Android and the OS version.
- [ ] First tap unlocked sound on that tablet (especially if it is an iPad).
- [ ] No accidental pinch-zoom, pull-to-refresh, or edge-swipe during the session.

---

## 9. Roadmap after the prototype **[Estimates, all rough]**
| Phase | Scope | Rough effort |
|---|---|---|
| **A. Core loop** | Mastery and review engine; placement check; daily path; hard stop and PIN; local save | 1–2 months |
| **B. First regions** | **Lantern Village and Numeral Hills** (R001–R026, M001–M016), then Blending Bridge and Count Trail if time; recorded audio for these; parent report v1 | 2–3 months |
| **C. Pilot** | Seth's children use it daily; track pass rates per level; fix hard levels; first pre/post measures | 1–2 months |
| **D. The rest of reading and math** | Lantern Hill through Vowel-Team Valley; Teen Town through Quickdraw Camp; decodable stories and audio | 6–10 months (content and audio are the bottleneck) |
| **E. Polish, store wrappers if selling, legal** | PWA install polish on iPad and Android; optional Capacitor wrappers and kids-category review; privacy policy; billing if selling | 2–3 months |
Assumes bots build, Seth reviews and records. Reading/math content is the main cost: the level map has **250 levels**; Mentava lists about 120 reading levels and about 2,500 activities for reading alone [M].

---

## 10. How to test whether it works (unchanged in spirit)
- **Measures:** DIBELS 8th Edition has Kindergarten–Grade 3 benchmark materials (Letter Naming Fluency, Phoneme Segmentation Fluency, Nonsense Word Fluency, Word Reading Fluency, Oral Reading Fluency), but the download terms are written for schools, no modification, no sale; **check with the University of Oregon before using them outside a school** [dibels.uoregon.edu; /materials/dibels]. For a 4-year-old at home, the main measures are our own: letter-sound checks (26 letters), blending lists (real and nonsense), numeral and counting checks, add/subtract within 10, all matched to the level map.
- **Design:** pre-test, then retest at 4, 8 and 12 weeks; log time used, levels passed, gate fails; include "did not work" cases; compare with an off-app routine if possible (a good phonics book and a willing parent, per Mentava's own founder [M]).
- **No outcome claims** until we have our own data. Mentava's claims are company-reported only [M].

---

## 11. Open questions for Seth (answered ones removed; most important first)
1. **Which tablet will the kids use?** Make, model, year, and iPadOS or Android version (and about how much RAM if you know it). M1 depends on it. If you have a second, older tablet, that is useful for a low-graphics check, but it is not required.
2. **Voice recording:** will you or a family member record the letter sounds, words and instructions? One consistent voice matters. (The first prototype needs about 50–100 short lines.)
3. **How much time per week can you give** to review milestones and test with your child (my estimate assumes about 3–5 hours a week)?
4. **Daily time:** is 10 minutes a day (range 5–15) right for your 4-year-old, with you sitting beside them at first?
5. The default is now alphabet-first (all 26 letters, then blending). The optional setting "Blend after six letters" is closer to the research. Do you want that setting visible to parents from the start, or hidden until after the pilot?
6. **Content tone:** original characters and stories, or classic public-domain material (nursery rhymes, fables)? Who should review all text for the wholesome rule?
7. **Look:** calm low-poly storybook style OK? Any favorite animals or themes for the village?
8. **Selling later:** keep that on a back burner until after the pilot, or plan the legal and billing work earlier?
9. **Name:** keep "Lanternvale" or choose another?

---

## Key sources (short)
**Research files:** `research/mentava.md` [M]; `research/learning-science.md` [LS] (NRP, WWC reading and math guides, Ehri, Rosenshine, Kim et al., Hirsh-Pasek et al., AAP 2016).
**Opened for this revision (Dec 5, 2026):**
- AAP policy, *Digital Ecosystems, Children, and Adolescents* (Pediatrics 2026;157(2):e2025075320): https://publications.aap.org/pediatrics/article/157/2/e2025075320/206129/ ; HealthyChildren summary (Jan 20, 2026).
- NELP summary: https://www.shanahanonliteracy.com/upload/publications/52/pdf/0013189x10369172.pdf ; Piasta & Wagner 2010: https://pmc.ncbi.nlm.nih.gov/articles/PMC2910925/ ; Cusiter et al. (2025): https://pmc.ncbi.nlm.nih.gov/articles/PMC12208012/
- Letters and Sounds Phase Two; UFLI Scope and Sequence (see `level-map.md`).
- Engines: three.js WebGPURenderer manual (https://threejs.org/manual/pages/webgpurenderer); Babylon.js tree-shaking docs; webcodingcenter Babylon size article; kramhash/frapx-bench; Godot web export docs; VibeStack Weekly Godot sizes; ranma.hashnode.dev Godot sizes; deml.io Unity WebGL tests; Unity web docs; PlayCanvas plans page; npm and GitHub APIs (downloads/stars) and jsDelivr (file sizes), measured Dec 5, 2026.
- WebGPU: developer.chrome.com WebGPU overview; web.dev (Nov 25, 2025); gpuweb Implementation Status; caniuse WebGPU.
- Comfort: gameaccessibilityguidelines.com; docs.xbox.com XAG 117.
- Performance rules of thumb: Vokint's StudyLog (community blog, Aug 26, 2025).
- Hosting and assets: Cloudflare Pages limits; kenney.nl/support and /assets/nature-kit; quaternius.com/faq and pack pages.
- COPPA: 16 CFR 312.2 (eCFR); Federal Register Apr 22, 2025; Finnegan (May 15, 2026).
- Prices: readingeggs.com/pricing; khanacademy.org/kids; teachyourmonster.org; hookedonphonics.com; DIBELS site.


**Opened or rechecked for revision 4 (Dec 5, 2026):**
- WebGL 2: https://caniuse.com/webgl2 ; web-features explorer (Chrome Android 58, Safari iOS 15); WebKit, "New WebKit Features in Safari 15" (https://webkit.org/blog/11989/new-webkit-features-in-safari-15/); Khronos Safari iOS page.
- three.js dropped WebGL 1 in **r163** (March 29, 2024): https://github.com/mrdoob/three.js/releases/tag/r163 ; PR https://github.com/mrdoob/three.js/pull/27836 ; Migration Guide r162 → r163.
- WebKit A8 WebGL 2 bug: https://bugs.webkit.org/show_bug.cgi?id=228904
- iPadOS 15 device lists (iPad 5th gen through Air 2 / mini 4 as last version for those two): Apple/everyiPad/9to5Mac roundups cited in the research session.
- Android OpenGL ES 3.0 from Android 4.3, manufacturer-dependent: https://developer.android.com/develop/ui/views/graphics/opengl/about-opengl
- Current Chrome requires Android 10+: https://support.google.com/chrome/answer/95346 ; https://support.google.com/chrome/a/answer/7100626 ; Chrome 139 drop of Android 8–9 (Chromium-dev PSA, June 18, 2025; 9to5Google, June 26, 2025).
- Vite `build.target` default `'baseline-widely-available'` = Safari 16.4 / iOS 16.4: https://vite.dev/config/build-options (opened Dec 5, 2026).
- WebKit storage policy (Safari 17 / iPadOS 17): https://webkit.org/blog/14403/updates-to-storage-policy/
- Audio unlock: MDN Web Audio best practices and autoplay guide; Apple archived iOS HTML5 audio/video device considerations.
- Guided Access: https://support.apple.com/en-us/111795 ; Android app pinning: https://support.google.com/android/answer/9455138
- App Store Kids category: https://developer.apple.com/kids/ ; Google Play Families Policy: https://support.google.com/googleplay/android-developer/answer/9893335

## Not verified (so not stated as fact)
Frame rates of any engine on Seth's tablet or on older iPads / budget Android tablets (M1 will measure); whether a given A8 iPad (Air 2, mini 4) can get a WebGL 2 context today; AI-bot quality by engine (judgment only); how Chrome or Safari speech recognition handles audio; whether Android Chrome will never evict an installed PWA's storage; current App Store and Play Store review fees and every kids-category clause; whether a local-only app "collects" under COPPA; any specific child motion-sickness threshold; Reading Eggs asterisk terms; PlayCanvas paid-plan prices; all cost and time estimates; all mastery and review thresholds (defaults).
