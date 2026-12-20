"""Kitchen Perfumery entry: writes the beginner inspired-by Black Opium recipe.

Stdlib only, deterministic, no network/model/clock access.
"""
import os

RECIPE = "Kitchen Black Opium (inspired-by, ~10g EDP)\nUse cosmetic-grade, skin-safe materials; check each supplier IFRA Cat.4 limit first—if lower, cut that oil and add alcohol.\nGloves on; weigh (0.01g scale) base, then heart, then top into glass vial:\nTop: pear accord 0.25g, pink pepper oil 0.08g, orange blossom accord 0.22g.\nHeart: black coffee accord 0.40g, jasmine accord/absolute 0.25g.\nBase: vanilla accord/absolute 0.35g, patchouli oil 0.12g, cedarwood oil 0.13g.\nConcentrate =1.80g. Add perfumer's alcohol 8.20g (total 10.00g, 18%). Cap, swirl gently until clear; if cloudy, rest then coffee-filter into 10ml spray bottle.\nMacerate sealed, cool/dark 3 weeks (min 2), gentle shake every few days; cure 1 more week after filtering. Label date/ingredients.\nSafety: flammable—no flame/heat, keep from children/eyes. Patch test: 1 spray inner elbow, wait 24h; stop/wash if red/itchy/burning. Never use undiluted, on broken/irritated skin, or if pregnant/allergic without advice."


def main():
    # Write the recipe as the single entry file.
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
