"""Load an authored frame manifest relative to its artwork directory."""
import base64
import json
from pathlib import Path
import struct

from portable import check, valid_id

EVENTS = {"pet.tap", "pet.grab", "pet.release", "release.complete", "agent.completed"}


def load_performance(path):
    path = Path(path)
    spec = json.loads(path.read_text(encoding="utf-8"))
    check(isinstance(spec, dict) and valid_id(spec.get("id")), "需要有效的角色标识 id")
    body = spec.get("bodyType")
    check(isinstance(body, str) and 0 < len(body.strip()) <= 80, "需要填写角色体型 bodyType")
    clips = spec.get("clips")
    if isinstance(clips, str):
        clips = json.loads((path.parent / clips).read_text(encoding="utf-8"))
    check(isinstance(clips, dict), "需要 clips 动作映射")
    events = spec.get("events")
    check(isinstance(events, dict) and all(key in EVENTS and valid_id(value) and value in clips
          for key, value in events.items()), "事件必须绑定到已制作的动作")
    cache = {}
    canvas = None
    for clip in clips.values():
        check(isinstance(clip, dict) and isinstance(clip.get("frames"), list), "需要动作帧列表")
        frames = []
        for source in clip["frames"]:
            check(isinstance(source, str) and source, "帧需要 PNG 路径或内嵌 PNG")
            if source not in cache:
                prefix = "data:image/png;base64,"
                data = (base64.b64decode(source[len(prefix):], validate=True) if source.startswith(prefix)
                        else (path.parent / source).read_bytes())
                check(len(data) >= 33 and data.startswith(b"\x89PNG\r\n\x1a\n") and data[12:16] == b"IHDR", "需要有效的 PNG 帧")
                size = struct.unpack(">II", data[16:24])
                check(min(size) > 0 and canvas in (None, size), "同一角色的帧画布必须一致")
                canvas = size
                cache[source] = prefix + base64.b64encode(data).decode("ascii")
            frames.append(cache[source])
        clip["frames"] = frames
    metadata = dict(version=1, id=spec["id"], bodyType=body, actions=list(clips), events=events)
    return metadata, clips


def pickup_module(events):
    # A sustained hold can end with either or both authored one-shot clips.
    states = {"held": {"motion": "held", "on": {"pet.cancel": "$resume"}}}
    current = states["held"]["on"]
    transition = "pet.release"
    for event, key in (("pet.release", "release"), ("release.complete", "landing")):
        if event in events:
            current[transition] = key
            current = states[key] = {"motion": key, "on": {"pet.grab": "held", "pet.cancel": "$resume"}}
            transition = "after"
    current[transition] = "$resume"
    return dict(id="pickup", kind="state-machine", api=1, version=1, priority=60,
                name="拎起与落地", enter={"pet.grab": "held"}, states=states)
