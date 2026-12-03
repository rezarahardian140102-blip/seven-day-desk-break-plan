"""Write the seven-day desk-break bounty entry using only the standard library."""

import os
from pathlib import Path


PLAN = """Desk reset | 5 min/day | No equipment. Sit tall, feet flat; move slowly; breathe through your nose; stop any move that hurts. All seated.
D1 10:00 Neck: ear toward shoulder, 15 sec/side; chin back level 5x3 sec. Look far 20 sec; 3 slow breaths.
D2 15:00 Shoulders: 10 slow backward rolls; squeeze shoulder blades 5x5 sec. Look far 20 sec; 3 slow breaths.
D3 10:00 Upper back/posture: hug yourself 20 sec; draw elbows back 5x5 sec. Look far 20 sec; 3 slow breaths.
D4 15:00 Low back/hips: tilt pelvis forward/back 10x; lean forward from hips 15 sec; lift each knee slightly 5x; sit tall 20 sec. Look far 20 sec; 3 slow breaths.
D5 10:00 Wrists/hands: palms up, gently extend wrists 15 sec; spread fingers 5x; sit tall, relax shoulders. Look far 20 sec; 3 slow breaths.
D6 15:00 Eyes/breath: look far 60 sec; blink 10x; ear toward shoulder 10 sec/side; sit tall, 5 slow breaths.
D7 15:00 Full body: 5 shoulder rolls; hug 20 sec; 10 pelvic rocks; sit tall. Look far 20 sec; 3 slow breaths.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PLAN, encoding="utf-8")


if __name__ == "__main__":
    main()
