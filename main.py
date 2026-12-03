"""One Pan, One Perfect Omelette — make.fun entry.

Writes the complete omelette recipe to /output/entry.txt.
Standard library only. Outside the grader's container,
MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
from pathlib import Path

RECIPE = 'GOLDEN FRENCH OMELETTE (serves 1)\n\n3 large eggs, 1 tbsp cold butter, 1 tsp butter for the pan, 2 tbsp grated Gruyère, 1 tbsp chopped chives, 1/4 tsp salt, a pinch of pepper.\n\n1. Beat eggs with salt and pepper 20 seconds, until just blended.\n2. Warm an 8-inch nonstick pan on medium-low 1 minute; melt the butter till foaming.\n3. Pour in the eggs; stir 20 seconds, scraping the edges, until soft curds form, top still wet.\n4. Stop stirring; scatter cheese and chives over half. Cook 20 seconds more, until edges set, center glistens.\n5. Tilt the pan, roll onto a warm plate, rest 30 seconds, serve at once.\n\nVARIATIONS\n- Salmon & dill: swap Gruyère for 2 tbsp flaked salmon, chives for 1 tsp dill.\n- Mushroom & thyme: sauté 3 sliced mushrooms in butter 2 minutes; add 1/2 tsp thyme.\n\nTIPS\n- Cold butter in the eggs melts as they cook, keeping curds creamy.\n- Take it off the heat while the center is glossy — it sets on the plate.\n- Never brown the butter or use high heat — that makes eggs rubbery.\n'

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
print(f"wrote {len(RECIPE)} characters to {out_dir / 'entry.txt'}")
