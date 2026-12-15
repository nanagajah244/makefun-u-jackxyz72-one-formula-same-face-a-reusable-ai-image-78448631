import os

ENTRY = """Locks verbatim; slots only change.
FACE LOCK Nara,28: long oval, high cheeks; almond dark-brown eyes one eye-width apart; straight low brows; narrow nose, round tip; thin upper/full lower lip; warm-tan porous skin, nose freckles, 2mm mole under her left eye; straight black hair, centre part, flat hairline.
STYLE+LIGHT: 35mm film, fine grain, soft contrast; cream/rust/deep-green, teal shadows, amber highlights, 4500K warm; key upper-left 45°, rim behind-right; no filter/plastic skin.
TEMPLATE: FACE+STYLE+[SCENE=rainy market][POSE=to camera][WARDROBE=rust coat][CAMERA=85mm f/2 eye-level]. New face: swap FACE only.
SCENES, locks fixed: 1 rainy market/umbrella/rust coat/85mm front; 2 train window/profile chin-on-hand/cream knit/50mm side; 3 night kitchen/laughing, mug/green apron/35mm waist-up.
CHECKLIST: reject eye spacing/shape, mole, parting/hairline drift; hands≠5 fingers; key not upper-left; neon/blue palette creep; airbrush/grain loss. Re-paste locks, never redescribe Nara.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
