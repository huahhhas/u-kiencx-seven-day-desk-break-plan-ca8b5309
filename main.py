"""Seven-day desk-break plan for office workers.

Writes the plan to /output/entry.txt (creating /output if needed).
Stdlib only.
"""

import os

ENTRY = """7-Day Desk-Break Plan (5 min/day)

Safety first: move slowly, never force a stretch, stop if anything hurts.

Day 1 - Neck & shoulders: slow chin tucks, 8 reps; shoulder rolls, 10 each way; ear-to-shoulder stretch, 15 sec each side.
Day 2 - Eyes & posture: look at something 6 m away for 20 sec, repeat 5 times; sit tall, squeeze shoulder blades gently, hold 5 sec, 8 reps.
Day 3 - Wrists & hands: wrist circles, 10 each way; spread fingers wide, hold 5 sec, 8 reps; gentle fist open-close, 10 reps.
Day 4 - Breathing reset: inhale 4 sec, exhale 6 sec, 6 rounds; slow neck half-circles, 5 each way.
Day 5 - Lower back & hips: seated gentle twist, hold 15 sec each side; march in place, 20 steps; stand, sway hips slowly, 10 each way.
Day 6 - Full-body stretch: arms overhead, reach up, hold 10 sec; slow side bend each way, hold 10 sec; ankle circles, 10 each foot.
Day 7 - Combine & repeat: pick your favourite move from each day, do each for 30 sec, then finish with 6 slow breaths.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
