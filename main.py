"""Save a week of gentle seated pauses for the workday."""

import os
from pathlib import Path


PLAN = """Seated desk pauses | Each under 5 min | No equipment. Feet flat. Move slowly and gently; stop if it hurts. Never force a stretch.
D1 09:30 Chin glide back 5x2s; ear to shoulder 10s/side. Sit tall; look far 20s; 3 easy breaths.
D2 14:00 Roll shoulders back 5x; hug yourself 15s. Sit tall; look far 20s; 3 easy breaths.
D3 11:00 Turn chest slightly, hips facing front, 10s/side. Sit tall; look far 20s; 3 easy breaths.
D4 15:00 Tilt pelvis forward/back 8x; lean from hips 10s. Sit tall; look far 20s; 3 easy breaths.
D5 10:00 Spread fingers 3x5s; palms down, lift hands at wrists 10s. Sit tall; look far 20s; 3 easy breaths.
D6 14:30 Straighten one knee, heel down, toes up 10s/side. Sit tall; look far 20s; 3 easy breaths.
D7 16:00 Hug yourself 15s; roll shoulders back 5x. Sit tall; look far 20s; 3 easy breaths.
"""


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(PLAN, encoding="utf-8")


if __name__ == "__main__":
    main()
