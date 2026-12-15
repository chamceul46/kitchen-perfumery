import os

ENTRY = """La Vie Est Belle-Inspired DIY Perfume (100 g, 20% EDP)
Notes (skin-safe fragrance oils):
Top: 2 g blackcurrant, 2 g pear (4 g)
Heart: 3 g iris, 2 g jasmine, 1 g orange blossom (6 g)
Base: 4 g praline, 3 g vanilla, 1 g patchouli, 2 g tonka bean (10 g)
Carrier: 80 g odorless perfumer's alcohol
Total: 4 + 6 + 10 + 80 = 100 g
Steps:
1. Tare a clean 120 mL glass bottle on a 1 g kitchen scale.
2. Weigh base oils (10 g) in; swirl 30 sec.
3. Add heart (6 g) then top oils (4 g), taring each; swirl 30 sec.
4. Add 80 g alcohol; cap tightly and invert 10 times.
5. Macerate capped in dark at 15-20°C for 14 days, swirling every 3 days.
Safety: Patch-test 1 drop on inner forearm and wait 24 hours before full wear."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
