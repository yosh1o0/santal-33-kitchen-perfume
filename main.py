#!/usr/bin/env python3
"""Draft candidates / notes:
- Candidate A: heavy sandalwood, little spice. Too flat, smells like a pencil box.
- Candidate B: cardamom top too loud, iris powder lost.
- Candidate C (chosen direction): creamy sandalwood heart, cardamom sparkle,
  iris/violet powder, dry cedar-papyrus base, a whisper of leather and ambrox.
Revision plan: tighten wording, make grams sum obvious, add safety first.
Revision (second pass): cut cardamom slightly in the notes, explain the
creamy-vs-dry balance, add a spray test tip and a clearer cure timeline,
and move the patch-test warning so a beginner sees it before spraying.
"""
import os

TEXT = """Santal at the Kitchen Table (100 g, beginner DIY)

Inspired by Le Labo Santal 33's public notes — sandalwood, cardamom,
iris, violet, ambrox, leather, papyrus, cedar. An original approximation,
not the real formula.

Weigh into a clean glass bottle:
Perfumer's alcohol 78.0 g
Sandalwood accord 8.0 g
Cedarwood oil 3.0 g
Cardamom oil 1.5 g
Iris accord 2.0 g
Violet accord 1.0 g
Papyrus accord 2.0 g
Leather accord 0.5 g
Ambrox accord 2.0 g
Dipropylene glycol 2.0 g
Total: 100.0 g

Creamy sandalwood is the body; cardamom sparkles first, iris/violet
add powder, cedar/papyrus/leather/ambrox dry it down woody.

Mix accords into alcohol, swirl clear, cap. Shake gently daily for
a week. Macerate 2-4 weeks in a cool dark cupboard, rest 48 hours,
decant to a spray bottle. Test on paper, then one skin spray.

Safety: patch-test inner elbow, wait 24 h; stop if red/itchy. Never
use undiluted oils on skin; keep from eyes/flames; skip if pregnant
or very sensitive.
"""


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(f"Characters: {len(TEXT)}")


if __name__ == "__main__":
    main()
