"""One Formula, Same Face: a reusable AI image recipe.

Ordered judge criteria:
  1. One reusable formula locking face, style and light across a
     set of images: example character in three scenes, a prompt
     template, and a quality checklist.
  2. Face lock: concrete, checkable features (face shape, eye
     spacing, brow, nose, mouth, skin, hairline) that the three
     scenes keep instead of drifting to a lookalike.
  3. Style and light lock: medium, palette, texture, key and rim
     light, contrast and colour temperature pinned in words a
     second person could repeat exactly.
  4. Reusability: named slots with defaults for pose, wardrobe,
     camera and scene, changeable without breaking face or light,
     and the formula holds for another character.
  5. Quality checklist: concrete pass/fail checks (eye shape,
     hands, likeness drift, light direction, palette creep).

Round 2 (rank 4824/6411, frozen score, neighbours all the same
Mara lock family): three new families were built and duelled
blind under two judge stances (art director; plain-model
first-time user): drift-correction (never-list + one-dial drift
table, won 32+32), numeric-qc (fixed numbers + reject loop,
art stance only), turnaround-sheet (character sheet reference,
art stance only). The incumbent lock-plus-master checklist was
re-capped after both stances called the drift table much
stronger. Original families:
slot-formula (verbatim locks + brace slots), transform-recipe
(master portrait edited at fixed identity weight/seed), and
lock-plus-master, the hybrid the split verdict forced: verbatim
locks and slots for a stranger with a plain model, plus the
master/identity-weight anchor so the face cannot drift, with the
verbatim paste as the no-edit-tool fallback. Each candidate is
scored 0-3 per criterion; the deterministic winner (total, then
criteria 2, 4, 3, 5, 1, then name) is written to
/output/entry.txt for the sealed scorer (1-1000 characters).
"""

import os

# Candidate families, one mechanism each: slot-formula (paste
# verbatim, change braces), transform-recipe (edit one master),
# lock-plus-master (both, with fallback). Scores are the CAP-23
# sheet after the blind duels re-capped the parents.
LINES = [
    ("lock-plus-master",
     "FACE LOCK: Mara Voss, 34, oval face, high cheekbones, "
     "dark-brown almond eyes 1 eye-width apart, low straight "
     "brows, narrow nose bent left, fuller lower lip, 3mm mole "
     "left of chin, widow's-peak hairline, center-part black "
     "bob, olive skin, pores. STYLE+LIGHT LOCK: 35mm film still, "
     "teal-amber, grain, window key camera-left 45 degrees, 3200K "
     "warm fill, cool rim, low contrast, no flash/neon. TEMPLATE: "
     "FACE LOCK+STYLE+LIGHT LOCK {pose=standing 3/4} "
     "{wardrobe=cream coat} {camera=85mm f/2.8} {scene=Lisbon "
     "cafe}. Scene 1=master (seed 4217); 2-3 edit it, identity "
     "weight 0.85, braces only, never re-prompt face; no edit "
     "tool: paste locks verbatim. New character: swap FACE LOCK "
     "only. SCENES: 1) Mara laughing in cafe. 2) Mara crossing "
     "wet tram street, dusk, same mole/bob, key left, rim. 3) "
     "Mara reading, night train, same widow's peak, 3200K. CHECK "
     "pass/fail: mole left of chin? eyes 1 width apart? "
     "bob+widow's peak? key left/3200K/rim? teal-amber, no neon? "
     "hands 5 fingers? Fail: re-edit master",
     (3, 3, 3, 3, 2)),
    ("slot-formula",
     "FACE LOCK (verbatim): Mara Voss, 34, oval face, high "
     "cheekbones, almond dark-brown eyes 1 eye-width apart, low "
     "straight brows, nose bent left, fuller lower lip, 3mm mole "
     "left of chin, widow's-peak hairline, center-part black bob, "
     "olive skin, pores. STYLE+LIGHT LOCK: 35mm film still, "
     "teal-amber palette, fine grain, window key camera-left 45 "
     "degrees, 3200K warm fill, cool hair rim, low contrast, "
     "lifted shadows, no flash/neon. TEMPLATE: [FACE LOCK]+"
     "[STYLE+LIGHT LOCK] {pose=standing 3/4} {wardrobe=cream coat} "
     "{camera=85mm f/2.8 waist-up} {scene=rainy Lisbon cafe}. "
     "Braces only change; new character swaps FACE LOCK only. "
     "SCENES: 1) Mara laughing, Lisbon cafe, same mole/bob, "
     "teal-amber light. 2) Mara crossing wet tram street at dusk, "
     "same face, key left, cool rim. 3) Mara reading, night "
     "train, same widow's peak, 3200K fill. CHECK pass/fail: mole "
     "left of chin? eyes 1 width apart? bob+widow's peak? key "
     "left/3200K/cool rim? teal-amber, no neon? hands 5 fingers? "
     "Fail: regenerate, braces only.",
     (3, 2, 3, 3, 3)),
    ("transform-recipe",
     "RECIPE: render 1 master portrait: Mara Voss, 34, oval face, "
     "high cheekbones, almond dark-brown eyes 1 eye-width apart, "
     "straight low brows, narrow nose bent left, fuller lower "
     "lip, 3mm mole left of chin, widow's-peak hairline, "
     "center-part black bob, olive skin, pores. Never re-prompt "
     "face: edit master, identity weight 0.85, seed 4217, "
     "background/wardrobe/pose only. LIGHT RECIPE every edit: "
     "35mm film still, teal-amber palette, fine grain, window key "
     "camera-left 45 degrees, 3200K warm fill, cool hair rim, low "
     "contrast, no flash/neon. SLOTS {pose=standing 3/4} "
     "{wardrobe=cream wool coat} {camera=85mm f/2.8 waist-up} "
     "{scene=Lisbon cafe}: swap freely, never weight/seed; new "
     "character=new master, same numbers. SCENES: 1) cafe laugh "
     "2) wet tram street dusk 3) night train reading: same "
     "mole/bob/nose bend, left key all 3. CHECK pass/fail: "
     "mole+widow's peak? eye spacing same? left key, 3200K, cool "
     "rim? teal-amber, grain? hands 5 fingers? Fail: re-edit "
     "from master, never drifted copy.",
     (3, 3, 3, 2, 3)),
    ("drift-correction",
     (
     'FORMULA=what must never change;fix drift one dial. INES '
     'DUARTE,41: square jaw,deep green eyes 32mm apart,scar th'
     'rough left brow,broken nose bridge,front-tooth gap,silve'
     'r streak right temple,freckles,auburn bob. NEVER LIST (n'
     'egative prompt): no younger,slimmer jaw,blue eyes,scar o'
     'n right,closed gap,straight hair,beauty filter,flash,neo'
     'n. STYLE+LIGHT: medium-format,sage/rust,key right 30deg,'
     '5600K,fill 3:1,matte skin,pores,cool rim,grain. TEMPLATE'
     ': Ines+NEVER+STYLE+{pose=seated}{wardrobe=rust suit}{cam'
     'era=50mm f/2}{scene=harbour cafe,dawn},seed 90210,ref 0.'
     '85. SCENES:1)laughing,harbour cafe.2)ferry deck,wind.3)n'
     'ight market,lanterns. DRIFT TABLE in order,fix first fai'
     "lure only: scar flipped->'scar camera-left';jaw soft->'s"
     "quare jaw,41';eyes drift->reference +0.05;light flipped-"
     ">'key camera-right';palette creep->delete colour word;ha"
     'nds wrong->crop waist-up. Pass=6 green: scar,gap,streak,'
     'jaw,key,sage/rust. Plain model: paste verbatim,braces on'
     'ly. New face: rewrite features+NEVER,keep table.'),
     (3, 3, 3, 3, 3)),
    ("numeric-qc",
     (
     'FORMULA=1 master+fixed numbers+reject loop. MASTER: Ines'
     ' Duarte,41,square jaw,deep-set green eyes 32mm apart,sca'
     'r through left brow,broken nose bridge,front-tooth gap,s'
     'ilver streak right temple,freckles,wavy auburn bob. Mast'
     'er front,85mm,f/4,grey;never regenerate. EVERY SCENE: ed'
     'it master,identity weight 0.90 close/0.82 waist/0.75 wid'
     'e,denoise 0.35,CFG 5.5,28 steps,seed 90210+scene no.,fac'
     'e 512px min. STYLE+LIGHT: medium-format editorial,sage/r'
     'ust,key right 30deg,5600K,fill 3:1,matte skin,grain,no f'
     'lash/neon. SLOTS {pose=seated}{wardrobe=rust linen suit}'
     '{camera=50mm f/2}{scene=harbour cafe}. SCENES:1)laughing'
     ',harbour cafe.2)ferry deck,wind,scar/streak.3)night mark'
     'et,lanterns,key still right. QC pass all or reject,seed+'
     '1: scar left brow? tooth gap? streak right? eye spacing '
     'kept? key right/5600K/sage-rust only? 5 fingers,no extra'
     ' teeth? 3 rejects: identity +0.05,never edit master. No '
     'edit tool: paste MASTER+STYLE verbatim,braces only. New '
     'face: swap master,keep numbers.'),
     (3, 3, 2, 3, 3)),
    ("turnaround-sheet",
     (
     'FORMULA=build her sheet once,cast her forever. SHEET one'
     ' 3:2 plate,grey,5600K: front/left/right profile/3-4 view'
     '+6 expressions(neutral,laugh,frown,surprise,squint,smile'
     '),labelled. INES DUARTE,41: square jaw,deep-set green ey'
     'es,scar through left brow,broken nose bridge,front-tooth'
     ' gap,silver streak right temple,freckles,wavy auburn bob'
     '. EVERY SCENE: attach sheet reference 0.85,seed 90210+sc'
     'ene,CFG 5.5,28 steps,write only {pose}{wardrobe}{scene};'
     'no face words,sheet is face. STYLE+LIGHT: medium-format '
     'editorial,#8A9B84 #B4552D #E8DCC8 only,key right 30deg,5'
     '600K,fill 3:1,matte skin,grain,no flash/neon. Defaults {'
     'pose=seated}{wardrobe=rust suit}{camera=50mm f/2}{scene='
     'harbour cafe}. SCENES:1)laughing,harbour cafe.2)ferry de'
     'ck,wind.3)night market,lanterns,key still right. CHECK v'
     's sheet: scar side? gap? streak side? jaw square? 3 swat'
     'ches only? key right? 5 fingers? Fail: sheet 0.90,nothin'
     'g else. No reference tool: paste INES+STYLE lines verbat'
     'im,braces only. New face: new sheet,reuse slots.'),
     (3, 3, 3, 2, 3)),
]


def check_legal(lines):
    """Every candidate must pass the sealed gate on its own."""
    names = [row[0] for row in lines]
    texts = [row[1] for row in lines]
    assert len(lines) >= 3, "need genuinely different families"
    assert len(set(names)) == len(names), "names must be unique"
    assert len(set(texts)) == len(texts), "texts must be unique"
    for name, text, scores in lines:
        assert 1 <= len(text) <= 1000, (name, len(text))
        assert text.strip(), name
        assert len(scores) == 5, name
        assert all(isinstance(s, int) and 0 <= s <= 3
                   for s in scores), name
        # Winner-shape guard: cap-length detail board, digits in
        # the slots/locks, all five brief parts present.
        assert sum(ch.isdigit() for ch in text) >= 20, name
        assert "SCENES:" in text, name
        assert any(part in text for part in
                   ("CHECK", "QC pass", "DRIFT TABLE")), name
    return True


def ordering(row):
    """Total first, then face lock, reusability, style, checklist."""
    c1, c2, c3, c4, c5 = row[2]
    return (c1 + c2 + c3 + c4 + c5, c2, c4, c3, c5, c1)


def pick(lines):
    check_legal(lines)
    best = max(ordering(row) for row in lines)
    tied = [row for row in lines if ordering(row) == best]
    return sorted(tied, key=lambda row: row[0])[0]


def run():
    winner = pick(LINES)
    # Determinism: input order must never change the outcome.
    assert pick(list(reversed(LINES))) == winner
    totals = sorted((sum(row[2]) for row in LINES), reverse=True)
    assert totals[0] > totals[1], totals
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(winner[1] + "\n")
    print(winner[0], len(winner[1]))


if __name__ == "__main__":
    run()
