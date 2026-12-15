import os

# Reusable formula: one verbatim LOCK sentence (face + style + light)
# pasted unchanged into every scene; only the bracketed slots change.
# Character: Mara Voss, chosen for checkable anchors (gap tooth, scar,
# asymmetric brows) that survive a scene swap and are easy to audit.
TEXT = """LOCK (paste verbatim, never reword): Mara Voss, 34, square jaw, wide-set grey-green eyes, left brow higher, straight nose, gap between front teeth, scar through right brow, dark bob, blunt fringe, matte skin, visible pores; 35mm film, muted teal-amber palette, soft grain; warm 3200K key light camera-left 45°, cool rim from behind right, low-contrast shadows.
TEMPLATE: [LOCK]+[SCENE]+[POSE: arms crossed]+[WARDROBE: charcoal coat]+[CAMERA: eye-level 50mm waist-up]. Change only slots; defaults shown.
1 Rainy tram stop, night: LOCK, wet platform, neon reflection, POSE waiting.
2 Sunlit bakery, morning: LOCK, flour counter, steam, POSE holding tray, WARDROBE apron over coat.
3 Rooftop, dusk: LOCK, skyline, string lights, POSE leaning on rail.
CHECK (any fail = regenerate): gap tooth and brow scar present? left brow higher? key still warm camera-left, rim cool? palette teal-amber, no pink creep? five fingers? grain kept, skin not airbrushed?"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
