# Verification

Entry: Lace-Edge Chili Cheese Tortilla

Gate checked locally on 2026-12-16:

- Ran `OUTPUT_DIR=/tmp/snack-out python3 -P -s main.py` (grader-style flags).
- `/tmp/snack-out/entry.txt` written successfully.
- Length: 596 characters / 596 bytes — inside the 1–600 character gate.
- UTF-8 decodable and not only white space.
- Exactly three ingredients listed: flour tortilla, shredded mozzarella or cheddar, chili crisp.
- `main.py` self-validates the gate and ingredient list before writing, and was not changed for this verification commit.
