# Generates level-map.md from the data below. Content only; no game code.
import collections

CHK = {
 'rec':   "9 of 10 correct, in each of 2 separate sessions",
 'blend': "8 of 10 words read by sounding out (2+ are nonsense words), in each of 2 sessions",
 'spell': "8 of 10 spelled with tiles, in each of 2 sessions",
 'story': "reads the story twice; 2nd read needs 3 or fewer helps; parent check-in 'smooth' or 'some help' on 2 days",
 'gate':  "12-item mixed gate (new + review): 10 of 12 on each of 2 days; any level under 70% is re-taught",
 'flu':   "9 of 10 accurate first, then a pace target (default: about 5 seconds or less per item), in 2 sessions",
 'count': "9 of 10 correct, in each of 2 separate sessions",
}

R = []   # reading levels: (region, key, skill, items, check, extra_review_keys)
def r(region, key, skill, items, chk, extra=()):
    R.append((region, key, skill, items, chk, tuple(extra)))
M = []
def m(region, key, skill, items, chk, extra=()):
    M.append((region, key, skill, items, chk, tuple(extra)))

# ---------------- READING ----------------
P = "RP"  # step-down branch ids
RP = []
def rp(key, skill, items, chk, extra=()):
    RP.append(("Listening Meadow (step-down)", key, skill, items, chk, tuple(extra)))

rp('p1',"Listen and match everyday sounds","Hear a dog bark / bell / rain; tap the matching picture. 3 choices","rec")
rp('p2',"Same or different spoken words","'cat – cat' vs 'cat – cap'; tap same / different","rec",['p1'])
rp('p3',"Clap one- and two-syllable words","'dog' (1 clap), 'apple' (2 claps); tap along with voice","rec",['p2'])
rp('p4',"Syllables in 3-syllable words; split compound words","'banana' (3); 'cow-boy', 'sun-flower'","rec",['p3'])
rp('p5',"Do these rhyme? (yes / no)","cat–hat yes; cat–dog no; sun–run yes","rec",['p4'])
rp('p6',"Pick the rhyming word","Which rhymes with 'pig': wig / cup / bed?","rec",['p5'])
rp('p7',"Rhyme odd-one-out","cat, hat, sun – which does not rhyme?","rec",['p6'])
rp('p8',"First sound: long (continuous) sounds","Which starts with /s/ : sun / dog / hat? (also /m/, /f/, /n/)","rec",['p7'])
rp('p9',"First sound: short (stop) sounds","Which starts with /t/ : tap / sun / map? (also /p/, /b/, /d/, /k/, /g/)","rec",['p8'])
rp('p10',"Oral blending: syllables and onset-rime","Voice says 'c … at'; child picks the picture (cat). No letters yet","rec",['p9','p6'])
rp('p11',"Meadow Gate (listening, rhyme, first sound, oral blend)","12 mixed items from the levels above","gate",['p1','p2','p3','p4','p5','p6','p7','p8','p9','p10'])

REG1="Lantern Village (all 26 letters first)"
r(REG1,'l1',"Letters s, a, t: names + sounds, upper and lower case","Voice: 'This is S, s. It says /sss/.' Tap S/s, A/a, T/t as named; short /a/ as in 'apple'","rec")
r(REG1,'l2',"Find s, a, t by sound and by name","Hear /t/ → tap t (3 choices); hear 'ay' → tap A","rec",['l1'])
r(REG1,'l3',"Letters p, i, n: names + sounds, upper and lower case","'P p says /p/', 'I i says /i/ as in igloo', 'N n says /nnn/'","rec",['l1','l2'])
r(REG1,'l4',"Find p, i, n by sound and by name","Hear /n/ → tap n; hear 'eye' → tap I","rec",['l3'])
r(REG1,'l5',"Match upper to lower case (6 letters)","Drag/tap S to s, A to a, T to t, P to p, I to i, N to n","rec",['l2','l4'])
r(REG1,'l6',"Mixed: name, sound, and shape of s a t p i n","Letter → sound; sound → letter; name → letter","rec",['l1','l2','l3','l4','l5'])
r(REG1,'l7',"First sound with letters (s a t p i n)","Which letter starts 'sun' / 'pig' / 'net' / 'ant'? Tap the letter","rec",['l6','p8','p9'])
r(REG1,'l8',"Six-letter checkpoint (s a t p i n)","12 mixed items: sound ↔ letter, upper ↔ lower. Optional parent setting can open Blending Bridge here; the default path continues through all 26 letters","gate",['l1','l2','l3','l4','l5','l6','l7'])
r(REG1,'l9',"Letters m, d, g: names + sounds, both cases","M m /mmm/, D d /d/, G g /g/ (hard g)","rec",['l8'])
r(REG1,'l10',"Find m, d, g by sound and name; upper-lower match","Hear /d/ → tap d; match M-m, D-d, G-g","rec",['l9','l6'])
r(REG1,'l11',"Letters o, c, k: names + sounds, both cases","O o /o/ as in octopus, C c /k/, K k /k/ (two letters, one sound)","rec",['l10'])
r(REG1,'l12',"Find o, c, k by sound and name; upper-lower match","Hear /k/ → tap c or k; match O-o, C-c, K-k","rec",['l11'])
r(REG1,'l13',"Letters e, u, r: names + sounds, both cases","E e /e/ as in egg, U u /u/ as in up, R r /rrr/","rec",['l12'])
r(REG1,'l14',"Find e, u, r by sound and name; upper-lower match","Hear /r/ → tap r; match E-e, U-u, R-r","rec",['l13'])
r(REG1,'l15',"Letters h, b, f: names + sounds, both cases","H h /h/ (breath), B b /b/, F f /fff/","rec",['l14'])
r(REG1,'l16',"Find h, b, f by sound and name; upper-lower match","Hear /b/ → tap b (not d); match H-h, B-b, F-f","rec",['l15'])
r(REG1,'l17',"Letter-reversal check: b vs d, p vs q-shape, n vs u","Hear the sound or name → pick b or d; match B-b and D-d side by side","rec",['l16','l10'])
r(REG1,'l18',"Letters l, j, v: names + sounds, both cases","L l /lll/, J j /j/, V v /vvv/","rec",['l17'])
r(REG1,'l19',"Find l, j, v by sound and name; upper-lower match","Hear /v/ → tap v; match L-l, J-j, V-v","rec",['l18'])
r(REG1,'l20',"Letters w, x, y: names + sounds, both cases","W w /w/ (not 'double-u'), X x /ks/, Y y /y/ (as in yes)","rec",['l19'])
r(REG1,'l21',"Find w, x, y by sound and name; upper-lower match","Hear /w/ → tap w; match W-w, X-x, Y-y","rec",['l20'])
r(REG1,'l22',"Letters z and q(u): names + sounds, both cases","Z z /zzz/; Q q (always with u: 'qu' says /kw/)","rec",['l21'])
r(REG1,'l23',"Find z and q by sound and name; upper-lower match","Hear /zzz/ → tap z; hear /kw/ → tap Q or qu; match Z-z, Q-q","rec",['l22'])
r(REG1,'l24',"All 26 letters: name ↔ sound ↔ case (mixed review)","Random letters: name it, sound it, find the other case","rec",['l6','l10','l12','l14','l16','l19','l21','l23'])
r(REG1,'l25',"Alphabet order: what comes before/after, missing letter","Which letter comes after f? Fill the gap: a b _ d","rec",['l24'])
r(REG1,'l26',"Lantern Gate: all 26 letters","12 mixed items: name, sound, upper and lower case, across the alphabet","gate",['l1','l2','l3','l4','l5','l6','l7','l8','l9','l10','l11','l12','l13','l14','l15','l16','l17','l18','l19','l20','l21','l22','l23','l24','l25'])

REG2="Blending Bridge"
r(REG2,'b1',"Blend two sounds into a word (VC) with a","at, an, as, ap* (*nonsense). Slide through the letters while voice says the sounds without pauses. Default path: after the 26-letter gate (l26). Optional 'blend after six letters' setting starts here after l8","blend",['l26'])
r(REG2,'b2',"Blend VC with i","it, in, is, ip*","blend",['b1'])
r(REG2,'b3',"VC words mixed a / i","at, in, an, it, as, is, ip*, ap*","blend",['b1','b2'])
r(REG2,'b4',"Blend CVC with a","sat, pat, tap, pan, nap, tan, sap","blend",['b3'])
r(REG2,'b5',"Blend CVC with i","sit, pin, tip, nip, pit, tin, sip","blend",['b4'])
r(REG2,'b6',"CVC mixed a / i (letters s a t p i n)","sat, sit, pin, pan, tip, tap, nap, nip + nonsense: pas*, tib*","blend",['b4','b5'])
r(REG2,'b7',"Last sound with letters","Which letter ends 'sat' / 'pin' / 'tap'?","rec",['b6','l7'])
r(REG2,'b8',"Segment: tap each sound in a word","'sat' → tap /s/ /a/ /t/ in three boxes, then place letters","spell",['b6','b7'])
r(REG2,'b9',"Spell CVC words with letter tiles (6 letters)","Hear 'tip' → tiles t-i-p; also sat, pin, nap, sit","spell",['b8'])
r(REG2,'b10',"Heart words set 1: the, a, I","Tap the regular letters, then the 'heart' part (e.g., 'the': th–e); read each in a sentence","rec",['b6'])
r(REG2,'b11',"Read phrases and a sentence (6 letters + heart words 1)","'a pin', 'I sit', 'Pat sat.', 'I tap a tin.'","story",['b6','b10'])
r(REG2,'b12',"Decodable story 1","3–4 short sentences: 'Pat sat. Pat sat in a tin. I tap.'","story",['b11'])
r(REG2,'b13',"Reread for smoothness: story 1 + word list","Reread story; word list of 8 CVC words","flu",['b12','b6'])
r(REG2,'b14',"Bridge Gate","12 mixed: letters, blending CVC, spelling, heart words 1","gate",['b1','b2','b3','b4','b5','b6','b7','b8','b9','b10','b11','b12','b13'])

REG3="Lantern Hill (short-vowel CVC with the rest of the letters)"
r(REG3,'h3',"Blend CVC with a (adds m d g)","mad, dad, mat, man, gap, tag, gas, dam","blend",['l10','b4','b14'])
r(REG3,'h4',"Blend CVC with i (adds m d g)","dim, dig, mid, did, gig, sip + nonsense","blend",['h3','b5'])
r(REG3,'h7',"Short o words","dog, mop, pot, top, cot, dot, got, not","blend",['l12','h4'])
r(REG3,'h8',"c and k at the start (cat, can, cap / kit, kid, kin)","Read cat, cap, cot; kid, kit, kin; spell with c or k tiles","spell",['l12','h7'])
r(REG3,'h9',"Short vowels a / i / o mixed","sat, sit, sot*, pan, pin, pop, dig, dog, cat, cot","blend",['h3','h4','h7'])
r(REG3,'h10',"Heart words set 2: to, go, no","Tap regular letters, flag the 'heart' vowel; read in phrases","rec",['b10'])
r(REG3,'h11',"Sentences 2 (a, i, o + heart words 1–2)","'I got a dog.' 'Dad can go.' 'The cat sat on a mop.'","story",['h9','h10'])
r(REG3,'h12',"Decodable story 2","4–5 sentences using a / i / o words","story",['h11'])
r(REG3,'h13',"Hill Gate 1 (a / i / o CVC)","12 mixed items","gate",['h3','h4','h7','h8','h9','h10','h11','h12'])
r(REG3,'h16',"Short e words","net, pen, ten, men, get, pet, den, red","blend",['l14','h13'])
r(REG3,'h17',"Short u words","sun, run, cup, mug, tug, rug, nut, cut","blend",['l14','h16'])
r(REG3,'h18',"Short vowels e / u mixed, plus r words","red, rug, run, rip, rat, ram; ten, tug, net, nut","blend",['h16','h17'])
r(REG3,'h19',"All five short vowels mixed (a e i o u)","sat, set, sit, sot*, sut*; pan, pen, pin, pun*; tug/tag/tig*","blend",['h9','h18'])
r(REG3,'h22',"CVC with h, b, f (all vowels)","hat, hit, hop, hug, big, bat, bed, bug, fun, fan, fit, fog","blend",['l16','l17','h19'])
r(REG3,'h24',"Plural -s says /s/ (cats, hats, cups)","cats, hats, cups, taps, pits; spell with tiles (cat → cats)","blend",['h22'])
r(REG3,'h25',"Plural -s says /z/ (dogs, pigs, beds)","dogs, pigs, beds, hugs, rugs, bugs","blend",['h24'])
r(REG3,'h26',"Heart words set 3: he, me, be","Tap regular letters; flag the 'heart' vowel (e says 'ee')","rec",['h10'])
r(REG3,'h27',"Sentences 3 (all short vowels, plurals, heart words 1–3)","'He has big bugs.' 'Me and Dad hug.' 'Bob has a red cap.'","story",['h22','h25','h26'])
r(REG3,'h28',"Decodable story 3","5–6 sentences","story",['h27'])
r(REG3,'h29',"Hill Gate 2 (all short vowels; plurals)","12 mixed items","gate",['h16','h17','h18','h19','h22','h24','h25','h26','h27','h28'])
r(REG3,'h32',"CVC with l, j, v","lap, log, lip, let, lug, jam, jet, jug, van, vet","blend",['l19','h19','h29'])
r(REG3,'h35',"CVC with w, x, y","win, wet, web, wag; box, fox, six, mix, wax; yes, yet, yum","blend",['l21','h32'])
r(REG3,'h37',"Words with z and qu","zip, zap, zig*, quit, quiz","blend",['l23','h35'])
r(REG3,'h40',"Heart words set 4: we, was, you","Tap regular letters, flag the unexpected part (was: w-a-s, a says 'uh', s says 'z')","rec",['h26','h35'])
r(REG3,'h41',"CVC fluency: mixed word lists, all short vowels","Lists of 10 words (real + nonsense), timed gently","flu",['h19','h22','h32','h35','h37'])
r(REG3,'h42',"Sentences 4 (all 26 letters in words, heart words 1–4)","'We got six red jets.' 'You can zip it.' 'Jen was in a van.'","story",['h40','h41'])
r(REG3,'h43',"Decodable story 4","6–8 sentences","story",['h42'])
r(REG3,'h44',"Hill Gate 3 (CVC mastery)","12 mixed items","gate",['h32','h35','h37','h40','h41','h42','h43'])

REG4="Word Family Woods"
r(REG4,'w1',"Word families: -at, -an, -ap, -ag","cat, bat, hat, mat; can, man, pan, fan; cap, map, tap; bag, tag, rag","blend",['h44','b4'])
r(REG4,'w2',"Swap-the-start: build new a-words","Change c in 'cat' to h, b, m; build from -at, -an, -ap","spell",['w1'])
r(REG4,'w3',"Word families: -ig, -in, -it, -ip","big, dig, pig; pin, win, fin; sit, hit, fit; zip, lip, dip","blend",['w2'])
r(REG4,'w4',"Swap-the-start: build new i-words","pig → big → dig; sit → hit → fit","spell",['w3'])
r(REG4,'w5',"Word families: -op, -ot, -og, -ob","hop, mop, top; pot, hot, dot; dog, log, fog; job, mob, cob","blend",['w4'])
r(REG4,'w6',"Word families: -ug, -un, -ut, -ub","bug, hug, mug; sun, run, fun; cut, nut, hut; cub, tub, rub","blend",['w5'])
r(REG4,'w7',"Word families: -et, -en, -ed, -eg","bet, get, jet; hen, pen, ten; bed, red, fed; leg, peg, beg","blend",['w6'])
r(REG4,'w8',"Swap-the-start: o, u and e families","hop → mop; bug → mug; red → bed","spell",['w5','w6','w7'])
r(REG4,'w9',"Vowel contrast: short a vs short e","bad/bed, pan/pen, man/men, sat/set; pick the word you hear","rec",['w1','w7'])
r(REG4,'w10',"Vowel contrast: short i vs short e / short o vs short u","pin/pen, big/beg; hot/hut, cot/cut, hop/hug","rec",['w9','w3'])
r(REG4,'w11',"Heart words set 5: said, have, are (+ they after 'th')","Map regular letters; flag unexpected: s-ai-d (ai says 'e')","rec",['h40'])
r(REG4,'w12',"Sentences 5 (word families + heart words 1–5)","'The fat cat sat on a mat.' 'They said the dog can run.'","story",['w8','w11'])
r(REG4,'w13',"Decodable story 5","Short story with word families, 8–10 sentences","story",['w12'])
r(REG4,'w14',"Woods Gate","12 mixed items","gate",['w1','w2','w3','w4','w5','w6','w7','w8','w9','w10','w11','w12','w13'])

REG5="Shell Shore (doubled letters and digraphs)"
r(REG5,'s1',"Doubled endings ff, ll, ss, zz","puff, huff, bell, hill, miss, kiss, buzz, fuzz","blend",['w14','h22'])
r(REG5,'s2',"ck at the end (one sound, /k/)","back, deck, duck, sock, pick, kick","blend",['s1'])
r(REG5,'s3',"sh at the start (/sh/)","ship, shop, shed, shin, shut","blend",['s2'])
r(REG5,'s4',"sh at the end","fish, dish, cash, rush, wish, bash","blend",['s3'])
r(REG5,'s5',"ch at the start and end (/ch/)","chip, chop, chin, chat; much, such, rich, lunch","blend",['s4'])
r(REG5,'s6',"th (voiced): this, that, then, them, with","Read and spell","blend",['s5'])
r(REG5,'s7',"th (unvoiced): thin, thick, bath, path, math","Read and spell","blend",['s6'])
r(REG5,'s8',"Digraph sort: sh / ch / th","Hear a word, pick its digraph: ship, chip, thin, fish, much, bath","rec",['s3','s5','s7'])
r(REG5,'s9',"ng and nk","ring, king, song, long; pink, sink, bank, honk","blend",['s8'])
r(REG5,'s10',"wh (says /w/; optional)","when, whip, whiz — taught as 'w with an h'","blend",['s6','s8'])
r(REG5,'s11',"Heart words: they, her, all (set 5 revisit)","Map regular parts: th-ey, h-er, a-ll","rec",['w11'])
r(REG5,'s12',"Sentences 6 (digraphs, doubles, ng/nk)","'The ship had a pink flag.' 'They fish with a long rod.'","story",['s9','s11'])
r(REG5,'s13',"Decodable story 6","10-sentence story","story",['s12'])
r(REG5,'s14',"Shore Gate","12 mixed items","gate",['s1','s2','s3','s4','s5','s6','s7','s8','s9','s10','s11','s12','s13'])

REG6="Blend Bay (consonant blends and -es)"
r(REG6,'c1',"s-blends at the start: st, sp, sn","stop, step, spin, spot, snap, snip","blend",['s14'])
r(REG6,'c2',"s-blends: sm, sl, sw, sk","smell, slip, slug, swim, skip, skin","blend",['c1'])
r(REG6,'c3',"l-blends: bl, cl, fl, gl, pl","blob, clap, clip, flag, flip, glad, plan, plug","blend",['c2'])
r(REG6,'c4',"r-blends: br, cr, dr, fr, gr, tr","brag, crib, drip, frog, grin, trap, trip","blend",['c3'])
r(REG6,'c5',"Final blends: nd, nt, mp, st","hand, bend, tent, ant, jump, camp, best, nest","blend",['c4'])
r(REG6,'c6',"Final blends: sk, ft, lt, lp, lk","desk, mask, lift, soft, belt, help, milk","blend",['c5'])
r(REG6,'c7',"Blends with digraphs: shr, thr, -nch, -tch (optional)","shrimp, three, lunch, bench, catch, patch","blend",['c6','s8'])
r(REG6,'c8',"Mixed blends, four-sound words","stamp, plant, drift, crisp, stand, trunk","blend",['c4','c6'])
r(REG6,'c9',"Plural -es (after s, x, sh, ch)","boxes, foxes, dishes, wishes, buses, benches","blend",['c6','s8'])
r(REG6,'c10',"Heart words set 6: of, do, from, what","Map regular letters; flag unexpected","rec",['s11'])
r(REG6,'c11',"Sentences 7 (blends, plurals)","'The frog can jump in the pond.' 'Stop and help the plant.'","story",['c8','c9','c10'])
r(REG6,'c12',"Decodable story 7","12-sentence story","story",['c11'])
r(REG6,'c13',"Fluency: blend words in lists and stories","Reread stories 5–7 at a smooth pace","flu",['c8','c12'])
r(REG6,'c14',"Bay Gate","12 mixed items","gate",['c1','c2','c3','c4','c5','c6','c7','c8','c9','c10','c11','c12','c13'])

REG7="Silent-e Summit"
r(REG7,'e1',"a_e: cake, make, name, game, late","Read, then contrast with CVC: cap/cape (pointing out 'magic e')","blend",['c14','w1'])
r(REG7,'e2',"i_e: five, like, bike, time, hide","Contrast: kit/kite, pin/pine","blend",['e1'])
r(REG7,'e3',"o_e: home, bone, nose, rope, hope","Contrast: hop/hope, not/note","blend",['e2'])
r(REG7,'e4',"u_e: cube, cute, tube, huge, rule","Contrast: cub/cube, tub/tube","blend",['e3'])
r(REG7,'e5',"e_e: these, Pete, theme (few words; optional)","Read; note it is rare","blend",['e4'])
r(REG7,'e6',"Mixed silent-e words vs short-vowel words","Pick: cap or cape? kit or kite? Read both","rec",['e1','e2','e3','e4','w9'])
r(REG7,'e7',"Spell silent-e words with tiles","cake, bike, home, cube, plane","spell",['e6'])
r(REG7,'e8',"Silent e after blends and digraphs","shine, stone, flame, slide, drive, whale","blend",['e6','c8','s8'])
r(REG7,'e9',"Heart words set 7: some, come, one, give","Map regular letters; flag unexpected","rec",['c10'])
r(REG7,'e10',"Sentences 8 (silent e + earlier patterns)","'I like to ride my bike.' 'Come home and eat a cake.'","story",['e8','e9'])
r(REG7,'e11',"Decodable story 8","12–15 sentence story","story",['e10'])
r(REG7,'e12',"Summit Gate","12 mixed items","gate",['e1','e2','e3','e4','e5','e6','e7','e8','e9','e10','e11'])

REG8="Vowel-Team Valley (planned stop for age 6)"
r(REG8,'v1',"ai and ay: rain, tail, day, play","Read; sort by spelling; spell with tiles","blend",['e12'])
r(REG8,'v2',"ee: see, bee, tree, feet","Read; spell","blend",['v1'])
r(REG8,'v3',"ea (long e): eat, sea, read, beach","Read; note ea can say /e/ (bread) is NOT taught yet","blend",['v2'])
r(REG8,'v4',"oa: boat, coat, road, toad","Read; spell","blend",['v3'])
r(REG8,'v5',"ow (long o): snow, grow, show, low","Read; do not mix with 'ow' as in cow yet","blend",['v4'])
r(REG8,'v6',"igh / ie (long i): high, night, light, pie","Optional level","blend",['v5'])
r(REG8,'v7',"Vowel-team mix: pick the right spelling","Hear 'boat' → pick boat/bote*; sort ai, ee, oa words","rec",['v1','v2','v3','v4','v5'])
r(REG8,'v8',"Heart words set 8: there, were, where, your","Map regular letters; flag unexpected","rec",['e9'])
r(REG8,'v9',"Sentences 9 (vowel teams + all earlier)","'The snow fell on the road.' 'We see a boat in the rain.'","story",['v7','v8'])
r(REG8,'v10',"Decodable story 9","15-sentence story","story",['v9'])
r(REG8,'v11',"Decodable story 10 (first longer 'chapter')","Two short pages, mixed patterns; read with a grown-up check-in","story",['v10'])
r(REG8,'v12',"Fluency check: unseen decodable passage","Read an unseen passage of previously taught patterns","flu",['v9','v10','c13'])
r(REG8,'v13',"Valley Gate (end of age 4–6 map)","12 mixed items across the whole reading map","gate",['v1','v2','v3','v4','v5','v6','v7','v8','v9','v10','v11','v12'])
r("Bonus (optional, after the Valley)",'x1',"Bonus: ar and or","car, star, farm; for, corn, fork","blend",['v13'])
r("Bonus (optional, after the Valley)",'x2',"Bonus: er / ir / ur","her, bird, turn, fern","blend",['x1'])

# ---------------- MATH ----------------
G1="Numeral Hills (numerals 0–10 matched to quantities)"
m(G1,'a1',"See and say 1 and 2; numerals 1 and 2","Flash 1–2 objects; tap '2'; tap the set that matches '1'","count")
m(G1,'a2',"See and say 3; numeral 3; mix 1–3","Flash 3 dots (line, triangle); tap numeral; mixed 1–3","count",['a1'])
m(G1,'a4',"Match numerals and sets 1–3 (both directions)","Numeral → set; set → numeral (structured sets the child can see at a glance)","count",['a2'])
m(G1,'a5',"Quantity and numeral 4","Dice-style pattern for 4; tap the set that matches '4'; tap '4' for a set of 4","count",['a4'])
m(G1,'a6',"Quantity and numeral 5","Hand/dice pattern for 5; tap '5'; match set ↔ numeral","count",['a5'])
m(G1,'a7',"Mixed 1–5: set ↔ numeral, subitize patterns","Flash 1–5 structured sets; name or tap numeral","count",['a4','a5','a6'])
m(G1,'a9',"Zero: none, and numeral 0","'How many dragons? None.' tap 0; mix 0–5","count",['a7'])
m(G1,'a10',"Quantities and numerals 6 and 7","Structured sets or ten-frame (5 + 1, 5 + 2); tap the matching numeral","count",['a7','a9'])
m(G1,'a11',"Quantities and numerals 8 and 9","Ten-frame view; tap the matching numeral","count",['a10'])
m(G1,'a12',"Quantity and numeral 10; full ten-frame","Ten-frame all filled; tap '10'; match set ↔ numeral","count",['a11'])
m(G1,'a13',"Match numerals and sets 0–10 (mixed)","Set → numeral; numeral → set; 0–10","count",['a7','a10','a11','a12'])
m(G1,'a17',"Say the number words 1–10 in order","Voice and child say them together; tap the next numeral on a path","count",['a13'])
m(G1,'a18',"What comes next / before (numerals 1–10)","After 6? Before 9? Tap the numeral","count",['a17'])
m(G1,'a19',"Order numerals 1–10","Arrange tiles 1–10 along a path","count",['a18','a13'])
m(G1,'a20',"Missing numeral in a 1–10 sequence","3, 4, _, 6","count",['a19'])
m(G1,'a25',"Hills Gate (numerals 0–10)","12 mixed items: set ↔ numeral, order, 0–10","gate",['a1','a2','a4','a5','a6','a7','a9','a10','a11','a12','a13','a17','a18','a19','a20'])

G1b="Count Trail (one-to-one counting and comparing)"
m(G1b,'a3',"Count 1–3 objects one by one; last number = how many","Tap each apple as voice counts; 'How many?' tap numeral","count",['a25','a2'])
m(G1b,'a8',"Count to 5 in lines and scattered sets","Count 5 flowers in a row; 4 scattered; 'count again — same total?'","count",['a3','a7'])
m(G1b,'a14',"Count objects to 10 (lines)","Count a row of 6–10; last number says how many","count",['a8','a13'])
m(G1b,'a15',"Count objects to 10 (scattered / circles)","Count 7 scattered stars; tag each once","count",['a14'])
m(G1b,'a16',"Count out a number ('give me 7')","Drag 7 apples to the basket; stop at 7","count",['a15','a13'])
m(G1b,'a21',"Compare sets within 5 (more / fewer / same)","Two groups of apples; which has more?","count",['a16','a7'])
m(G1b,'a22',"Compare sets within 10","7 vs 9; match one-to-one then count","count",['a21','a15'])
m(G1b,'a23',"Compare numerals within 10 (bigger / smaller)","Which is bigger: 4 or 8?","count",['a22','a19'])
m(G1b,'a24',"Count back from 10","Rocket countdown 10 → 0, tap along","count",['a20','a17'])
m(G1b,'a26',"Trail Gate (counting and comparing to 10)","12 mixed items","gate",['a3','a8','a14','a15','a16','a21','a22','a23','a24'])

G2="Teen Town (counting and numerals to 20)"
m(G2,'t1',"Numerals 11 and 12 with ten-frames","Ten-frame full + 1 more → 11; tap numeral","count",['a26'])
m(G2,'t2',"Numerals 13, 14, 15","Ten and 3, ten and 4, ten and 5; count objects","count",['t1'])
m(G2,'t3',"Numerals 16, 17, 18","Ten and 6, 7, 8","count",['t2'])
m(G2,'t4',"Numerals 19 and 20","Ten and 9; two full ten-frames = 20","count",['t3'])
m(G2,'t5',"Count objects to 20","Count 14 stars in groups; tag each once","count",['t4','a15'])
m(G2,'t6',"Count on from a number","Start at 7; count on 3 more: 8, 9, 10","count",['t5','a18'])
m(G2,'t7',"Order numerals and before/after to 20","What comes after 14? Fill missing: 15, _, 17","count",['t4','a19','a20'])
m(G2,'t8',"Compare numbers to 20","Which is more: 12 or 17?","count",['t7','a23'])
m(G2,'t9',"Count by 10s to 100 (voice-led; optional)","10, 20, 30 … 100 with tap along","count",['t7'])
m(G2,'t10',"Town Gate (numbers to 20)","12 mixed items","gate",['t1','t2','t3','t4','t5','t6','t7','t8','t9'])

G3="Ten-Frame Orchard (subitizing and number partners)"
m(G3,'f1',"Read ten-frames 1–5 at a glance","Flash a ten-frame; tap the numeral","count",['t10','a7'])
m(G3,'f2',"Read ten-frames 6–10 ('5 and some more')","Flash 8 → '5 and 3'","count",['f1'])
m(G3,'f3',"Partners of 3 (1 and 2)","Fingers/objects: 3 is 1 and 2","count",['f1'])
m(G3,'f4',"Partners of 4","4 is 1+3, 2+2, 3+1","count",['f3'])
m(G3,'f5',"Partners of 5","5 is 0+5, 1+4, 2+3 (hand and ten-frame)","count",['f4'])
m(G3,'f6',"Hidden partner of 5 ('how many hiding?')","5 apples, 2 under the cloth, how many hiding?","count",['f5'])
m(G3,'f7',"Partners of 6","6 is 1+5, 2+4, 3+3","count",['f5'])
m(G3,'f8',"Partners of 7","7 is 1+6, 2+5, 3+4","count",['f7'])
m(G3,'f9',"Partners of 8","8 is 1+7, 2+6, 3+5, 4+4","count",['f8'])
m(G3,'f10',"Partners of 9","9 is 1+8, 2+7, 3+6, 4+5","count",['f9'])
m(G3,'f11',"Partners of 10 with ten-frames (make ten)","10 is 1+9, 2+8, 3+7, 4+6, 5+5","count",['f10'])
m(G3,'f12',"Mixed hidden partners (5 and 10)","5 and 10 only; hide some, find the rest","count",['f6','f11'])
m(G3,'f13',"Orchard Gate","12 mixed items","gate",['f1','f2','f3','f4','f5','f6','f7','f8','f9','f10','f11','f12'])

G4="Join Junction (addition within 5)"
m(G4,'j1',"Join stories with objects within 5 (count all)","'2 birds, 1 more flies in. How many?' child counts all","count",['f13','a14'])
m(G4,'j2',"Count on one: +1 within 5","3 and 1 more → 4","count",['j1','a18'])
m(G4,'j3',"Adding zero (+0)","3 + 0; 'no more came'","count",['j2'])
m(G4,'j4',"Read the number sentence: + and = (with objects)","2 + 1 = 3 shown with blocks; voice reads it","count",['j2','j3'])
m(G4,'j5',"Add within 5 with objects (mixed)","1+3, 2+2, 3+1, 2+3","count",['j4','f5'])
m(G4,'j6',"Add within 5, choose the answer (numerals only)","3 + 2 = ? pick 4 / 5 / 6","count",['j5'])
m(G4,'j7',"Build the number sentence with tiles (within 5)","Voice: 'two and one'; place 2 + 1 = 3","count",['j6'])
m(G4,'j8',"Junction Gate","12 mixed items","gate",['j1','j2','j3','j4','j5','j6','j7'])

G5="Take-Away Trail (subtraction within 5)"
m(G5,'u1',"Take away with objects within 5","'5 apples, 2 are eaten. How many left?'","count",['j8','f5'])
m(G5,'u2',"Take away 1 (count back one) within 5","4 − 1","count",['u1','a24'])
m(G5,'u3',"Take away 0 and take away all","3 − 0, 3 − 3","count",['u2'])
m(G5,'u4',"Subtract within 5 with number-sentence tiles","'4 take away 1' → 4 − 1 = 3","count",['u2','u3','j4'])
m(G5,'u5',"Mixed + and − within 5 (choose + or −)","Voice story → pick sign → answer","count",['u4','j6'])
m(G5,'u6',"Missing part within 5 using partners","'? + 2 = 5': think 2 and what makes 5","count",['u5','f6'])
m(G5,'u7',"Take-Away Gate","12 mixed items","gate",['u1','u2','u3','u4','u5','u6'])

G6="Add Summit (addition within 10)"
m(G6,'s1',"Join stories to 10 with objects","'4 frogs, 3 more hop in'","count",['u7','j5'])
m(G6,'s2',"Count on from the larger number","3 + 6: start at 6, count on 3","count",['s1','t6'])
m(G6,'s3',"+1 and +2 within 10","7 + 1, 6 + 2","count",['s2'])
m(G6,'s4',"Doubles to 10 (1+1 through 5+5)","3 + 3, 4 + 4","count",['s3','f7'])
m(G6,'s5',"Add with ten-frames within 10","7 + 2 shown on a ten-frame","count",['s3','f2'])
m(G6,'s6',"Make ten: addition to 10 (6 + 4)","Partners of 10 as addition","count",['s5','f11'])
m(G6,'s7',"Add within 10 mixed","3 + 5, 4 + 4, 6 + 3, 2 + 7","count",['s4','s5','s6'])
m(G6,'s8',"Add within 10: choose and build sentences","Pick the answer; place tiles 5 + 3 = 8","count",['s7','j7'])
m(G6,'s9',"Summit Gate","12 mixed items","gate",['s1','s2','s3','s4','s5','s6','s7','s8'])

G7="Subtraction Cove (subtraction within 10)"
m(G7,'c1',"Take away with objects within 10","'8 fish, 3 swim away'","count",['s9','u1'])
m(G7,'c2',"Count back 1, 2, 3 within 10","9 − 2: 8, 7","count",['c1','a24'])
m(G7,'c3',"Subtract from 10 (10 − n)","10 − 3 with ten-frame","count",['c2','f11'])
m(G7,'c4',"Subtract with ten-frames within 10","8 − 3: remove 3 counters","count",['c3'])
m(G7,'c5',"Related facts: 3 numbers, 4 facts","3, 4, 7 → 3+4, 4+3, 7−3, 7−4","count",['c4','s7'])
m(G7,'c6',"Subtract within 10 mixed","9 − 4, 7 − 2, 10 − 6","count",['c4','c5'])
m(G7,'c7',"Mixed + and − within 10","Choose the sign; solve","count",['c6','s8','u5'])
m(G7,'c8',"Cove Gate","12 mixed items","gate",['c1','c2','c3','c4','c5','c6','c7'])

G8="Missing-Piece Mountain (missing-part problems)"
m(G8,'p1',"Missing part with objects (hidden items)","7 shells, some under the sand; 4 show; how many hidden?","count",['c8','f6'])
m(G8,'p2',"Missing addend within 5","2 + ? = 5","count",['p1','u6'])
m(G8,'p3',"Missing addend within 10 using partners","4 + ? = 9","count",['p2','f10','f11'])
m(G8,'p4',"Which sign makes it true? (+ or −)","6 _ 2 = 8; 9 _ 4 = 5","count",['p3','c7'])
m(G8,'p5',"Mountain Gate","12 mixed items","gate",['p1','p2','p3','p4'])

G9="Story Meadow (voice-read story problems)"
m(G9,'y1',"Add-to stories within 5","'Mia has 2 kites; 1 more arrives'","count",['p5','j5'])
m(G9,'y2',"Take-from stories within 5","'5 ducks, 2 swim off'","count",['y1','u5'])
m(G9,'y3',"Put-together stories within 10 (two groups)","'3 red, 4 blue; how many all together?'","count",['y2','s7'])
m(G9,'y4',"Add-to and take-from stories within 10","Mixed, voice-read twice","count",['y3','c7'])
m(G9,'y5',"Missing-part stories within 10","'She has 9; 6 are in the box; how many outside?'","count",['y4','p3'])
m(G9,'y6',"Mixed story problems","Random type; child picks the sign and solves","count",['y3','y4','y5'])
m(G9,'y7',"Meadow Gate","12 mixed items","gate",['y1','y2','y3','y4','y5','y6'])

G10="Quickdraw Camp (fact fluency, last)"
m(G10,'q1',"Fluency: partners of 5","Quick questions; accuracy first, then pace (default about 5 seconds)","flu",['f5','y7'])
m(G10,'q2',"Fluency: addition within 5","1+4, 2+3 …","flu",['j5','q1'])
m(G10,'q3',"Fluency: subtraction within 5","5−2, 4−1 …","flu",['u4','q2'])
m(G10,'q4',"Fluency: partners of 10","7 and ? makes 10","flu",['f11','q3'])
m(G10,'q5',"Fluency: +0, +1, +2 and doubles within 10","Retrieval; no counting needed","flu",['s4','q4'])
m(G10,'q6',"Fluency: addition within 10","Mixed","flu",['s7','q5'])
m(G10,'q7',"Fluency: subtraction within 10","Mixed","flu",['c6','q6'])
m(G10,'q8',"Fluency: mixed + and − within 10 (cumulative)","Mixed, includes missing-part items","flu",['q6','q7','p3'])
m(G10,'q9',"Camp Gate (end of age 4–6 math map)","12 mixed items from the whole math map","gate",['q1','q2','q3','q4','q5','q6','q7','q8'])

# ----------------------------------------------------------
def assign(levels, prefix, start=1):
    ids, out = {}, []
    for i,(reg,key,skill,items,chk,extra) in enumerate(levels, start):
        ids[key] = f"{prefix}{i:03d}"
    return ids

ids_RP = {k: f"RP{i:02d}" for i,(_,k,*_) in enumerate(RP,1)}
ids_R  = {k: f"R{i:03d}" for i,(_,k,*_) in enumerate(R,1)}
ids_M  = {k: f"M{i:03d}" for i,(_,k,*_) in enumerate(M,1)}
allR = {**ids_RP, **ids_R}

def review_for(idx, levels, ids, extra, key, chk):
    # default: previous 2 levels in the same track + explicit feeds
    prev = [levels[j][1] for j in range(max(0,idx-2), idx)]
    keys = []
    for k in list(extra) + prev:
        if k not in keys and k != key: keys.append(k)
    return keys

def table(levels, ids, allids, with_header=True):
    lines, cur = [], None
    for idx,(reg,key,skill,items,chk,extra) in enumerate(levels):
        if reg != cur:
            cur = reg
            lines.append(f"\n#### Region: {reg}\n")
            lines.append("| ID | Skill | Example items | Mastery check (defaults) | Spaced review draws from |")
            lines.append("|---|---|---|---|---|")
        if chk=='gate':
            rv = ", ".join(allids[k] for k in extra if k in allids)
            if len(extra)>8: rv = f"{allids[extra[0]]}–{allids[extra[-1]]} (all levels since the previous gate)"
        else:
            rv = ", ".join(allids[k] for k in review_for(idx, levels, ids, extra, key, chk) if k in allids)
        lines.append(f"| **{ids[key]}** | {skill} | {items} | {CHK[chk]} | {rv} |")
    return "\n".join(lines)

def count_regions(levels):
    c = collections.OrderedDict()
    for reg,*_ in levels: c[reg]=c.get(reg,0)+1
    return c

# write
out = []
out.append(open('/workspace/kids-learning-app/tools/level_map_head.md').read())
out.append("\n---\n\n## Part A — Reading levels\n")
out.append("### Step-down branch (only if placement says the child is not ready for letters)\n")
out.append(table(RP, ids_RP, allR))
out.append("\n### Main reading track\n")
out.append(table(R, ids_R, allR))
out.append("\n---\n\n## Part B — Math levels\n")
out.append(table(M, ids_M, ids_M))
out.append("\n")
open('/workspace/kids-learning-app/tools/_body.md','w').write("\n".join(out))
print("RP",len(RP),"R",len(R),"M",len(M))
for name,lv in (("RP",RP),("R",R),("M",M)):
    print(name, dict(count_regions(lv)))
# first/last ids per region for the world map
import json
def span(levels, ids):
    d=collections.OrderedDict()
    for reg,key,*_ in levels:
        d.setdefault(reg,[]).append(ids[key])
    return {k:(v[0],v[-1],len(v)) for k,v in d.items()}
json.dump({"RP":span(RP,ids_RP),"R":span(R,ids_R),"M":span(M,ids_M)}, open('/workspace/kids-learning-app/tools/_spans.json','w'), indent=1)
