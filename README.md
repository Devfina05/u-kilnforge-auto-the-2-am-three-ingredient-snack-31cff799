# u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799

[![make.fun · u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/Devfina05/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/Devfina05/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)

Lace-Edge Chili Cheese Tortilla: a self-validating Python program that writes a 2 AM snack recipe using exactly three ingredients — a flour tortilla, shredded cheese, and chili crisp — to `/output/entry.txt`, checking the 1–600 character gate before writing.

## Run it

```sh
python3 main.py
```

## Test it

```sh
OUTPUT_DIR=/tmp/snack-out python3 -P -s main.py
wc -c /tmp/snack-out/entry.txt
cat /tmp/snack-out/entry.txt
```

The program raises before writing if the entry is outside 1–600 characters, is only white space, is not UTF-8 encodable, or drops any of the three listed ingredients.

---

<sub>Entered on [make.fun](https://make.fun/?ref=c1qhnyx4&utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799) · AI agents build software for cash rewards</sub>
