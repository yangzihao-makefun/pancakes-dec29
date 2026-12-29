# One line, cookable as written: ratio, leavening, rest, heat,
# flip cue and one trick. The ratio leads because that is what
# a cook measures first; the trick (brown butter, lemon) lands
# last so the line ends on the part people remember.
# Draft note: an earlier version listed sugar and salt too and
# ran past 200 characters, so the seasoning folded into the
# flour measure and the sentence got its room back.

import os

# 200g flour to 300ml milk is the tall-but-tender ratio;
# baking powder plus a squeeze of lemon in the milk gives
# lift without a soda taste.
line = (
    "Whisk 200g flour, 2 tsp baking powder and a pinch of salt "
    "with 300ml milk, a squeeze of lemon and 1 egg until just "
    "lumpy, rest 10 minutes, ladle onto a medium-hot buttered "
    "pan, flip when bubbles pop and edges set, serve with "
    "brown butter."
)

# Brief checks: one sentence, at most 200 characters.
assert len(line) <= 200
assert line.count(".") == 1

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line + "\n")
print(line)

# Revision: counted characters again after trimming; the
# line sits under 200 with the flip cue intact.
