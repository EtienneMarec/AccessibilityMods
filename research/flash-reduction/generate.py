"""Write the flash test sequences as lossless videos, for external judges.

WARNING: most of these sequences can trigger seizures. They are made to be read
by programs. Do not watch them, do not publish them.
"""

import argparse
import tomllib
from pathlib import Path

import cv2

from flashlab.sequences import FPS, HEIGHT, SEQUENCES, WIDTH

HERE = Path(__file__).parent
HAZARD_PREFIX = "HAZARD-DO-NOT-WATCH_"
WARNING = """\
WARNING: RISK OF SEIZURES

The videos in this folder contain flashing images made to exceed the limits used
against photosensitive seizures. They are test data for programs. Do not open
them in a video player, do not share them, do not publish them.

Files without HAZARD in their name are calmer, but that does not make them safe.
"""


def load_expected():
    return tomllib.loads((HERE / "expected.toml").read_text("utf-8"))


def file_name(name, entry):
    return ("" if entry.get("calm") else HAZARD_PREFIX) + name + ".avi"


def write_video(path, frames):
    """Write RGB frames without any loss (FFV1 codec)."""
    video = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"FFV1"), FPS, (WIDTH, HEIGHT))
    if not video.isOpened():
        raise RuntimeError(f"cannot write {path} with the FFV1 codec")
    try:
        for frame in frames:
            video.write(cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))
    finally:
        video.release()


def main(arguments=None):
    expected = load_expected()
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--list", action="store_true", help="list the sequences, write nothing")
    parser.add_argument("--only", nargs="+", metavar="NAME", choices=list(expected), help="write only these")
    parser.add_argument("--out", type=Path, default=HERE / "out", help="output folder (default: out)")
    parser.add_argument(
        "--allow-hazardous",
        action="store_true",
        help="also write the sequences that can trigger seizures",
    )
    options = parser.parse_args(arguments)
    names = options.only or list(expected)

    if options.list:
        print(f"{'name':22}{'kind':11}{'wcag':10}{'xag':10}iris (predicted)")
        for name in names:
            entry = expected[name]
            kind = "calm" if entry.get("calm") else "hazardous"
            print(f"{name:22}{kind:11}{entry['wcag']:10}{entry['xag']:10}{entry['iris']}")
        return

    skipped = [n for n in names if not (expected[n].get("calm") or options.allow_hazardous)]
    options.out.mkdir(parents=True, exist_ok=True)
    (options.out / "WARNING.txt").write_text(WARNING, "utf-8")
    if options.allow_hazardous:
        print(WARNING)
    for name in names:
        if name not in skipped:
            path = options.out / file_name(name, expected[name])
            write_video(path, SEQUENCES[name]())
            print(f"wrote {path.name} ({path.stat().st_size / 1e6:.1f} MB)")
    if skipped:
        print("Not written, they can trigger seizures: " + ", ".join(skipped))
        print("Use --allow-hazardous to write them. Do not watch them.")


if __name__ == "__main__":
    main()
