import os

# Inspired-by La Vie Est Belle, public notes only, every ingredient
# in grams on a kitchen scale. Fragrance oils total 6.0 g in 24.0 g
# perfumer's alcohol = 30.0 g at 20%, a standard EDP strength.
# Order base -> heart -> top, short two-week rest, one patch-test
# sentence last and nothing after it.
TEXT = """Inspired-by La Vie Est Belle, 30 g EDP from its public notes: juicy pear-blackcurrant over iris-jasmine, settling into praline-vanilla warmth.
You need fragrance oils, perfumer's alcohol 24.0 g, a dark glass bottle and a 0.1 g kitchen scale; tare the bottle on the scale.
Base: praline accord 1.0 g, vanilla 0.8 g, patchouli 0.4 g, tonka bean 0.2 g.
Heart: jasmine 0.9 g, iris 0.7 g, orange blossom 0.6 g.
Top: pear 0.8 g, blackcurrant 0.6 g.
Weigh base in first and swirl, then heart, then top; add the alcohol last, cap, shake gently one minute and label with the date.
Rest cool and dark 14 days, shaking daily in week one; chill overnight, then filter through a coffee filter into a spray bottle.
Patch-test on the inner elbow and wait 24 hours before wearing."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
