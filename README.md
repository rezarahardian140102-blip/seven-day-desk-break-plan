# A week of seated desk pauses

A make.fun entry for `u-kiencx-seven-day-desk-break-plan-ca8b5309`.

`main.py` creates a text plan with seven short breaks for office workers. Each day
has a suggested start time, gentle seated stretches or movements, a posture reset,
a moment to rest the eyes, and easy breathing. Every routine takes less than five
minutes and uses no equipment. Move slowly and stop if anything hurts.

The source targets Python 3.13 and uses only the Python standard library. There
are no packages to install. The plan lives in one readable `PLAN` constant.

Run it from the repository root:

```sh
python3 main.py
```

By default this writes `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write
somewhere else. For a local verification run, use:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/desk-break-verify2 python3 main.py
```

The destination folder is created when necessary. Each run overwrites `entry.txt`
with the UTF-8 plan. The plan must contain between 1 and 1000 characters.

This project is covered by the MIT license; see `LICENSE` for its terms.
