"""Compile six aligned full-body drawings into portable clips and a pickup module."""
import argparse
import base64
import json
from pathlib import Path
import struct

SEQUENCE = {
    "idle": (900, True, ("stand",)),
    "held": (320, True, ("dangle", "swing")),
    "release": (130, False, ("swing", "reach")),
    "landing": (115, False, ("contact", "crouch", "crouch", "stand")),
}
INTERRUPTS = {"pet.grab": "held", "pet.cancel": "$resume"}
PICKUP = {
    "id": "articulated-pickup", "kind": "state-machine", "api": 1,
    "version": 1, "priority": 60, "name": "拎起、松手、落地",
    "enter": {"pet.grab": "held"},
    "states": {
        "held": {"motion": "held", "on": {"pet.release": "release", "pet.cancel": "$resume"}},
        "release": {"motion": "release", "after": "landing", "on": INTERRUPTS},
        "landing": {"motion": "landing", "after": "$resume", "on": INTERRUPTS},
    },
}

def compile_clips(directory):
    frames = {}
    canvas = None
    sequence = dict(SEQUENCE)
    touch = ("notice", "nuzzle")
    if any((directory / (pose + ".png")).exists() for pose in touch):
        sequence["pet"] = (180, False, ("notice", "nuzzle", "nuzzle", "notice", "stand"))
    for _, _, poses in sequence.values():
        for pose in poses:
            if pose in frames:
                continue
            path = directory / (pose + ".png")
            data = path.read_bytes()
            if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
                raise ValueError(f"{path} must be a PNG")
            size = struct.unpack(">II", data[16:24])
            if canvas and size != canvas:
                raise ValueError(f"{path} uses {size}, expected {canvas}")
            canvas = size
            frames[pose] = "data:image/png;base64," + base64.b64encode(data).decode("ascii")
    return {key: {"frameMs": ms, "loop": loop, "frames": [frames[p] for p in poses]}
            for key, (ms, loop, poses) in sequence.items()}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("poses", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    clips = compile_clips(args.poses)
    args.output.mkdir(parents=True, exist_ok=True)
    for name, value in (("clips.json", clips), ("pickup.json", PICKUP)):
        (args.output / name).write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

if __name__ == "__main__":
    main()
