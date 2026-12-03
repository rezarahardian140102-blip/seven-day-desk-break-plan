# Seven-day desk-break plan

Entry for make.fun competition `u-kiencx-seven-day-desk-break-plan-ca8b5309`.

The program writes one UTF-8 text file containing seven gentle seated desk-break
routines, each under five minutes and requiring no equipment. Each day includes
movement, posture work, eye rest, and slow breathing. The complete plan is a single
readable constant in `main.py`.

Requires Python 3.13 and only the standard library. Run:

```sh
python3 main.py
```

The default output is `/output/entry.txt`. To choose another output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/desk-break-output python3 main.py
```

The program creates the output directory if needed and replaces `entry.txt` on
each run. Source code is licensed under the MIT license in `LICENSE`.
