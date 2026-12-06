# Author frames for a character's body

Choose a neutral pose and keep the camera, head scale, markings, light and accessories consistent. Draw transparent full-body PNGs around the actual support points.

| Body | Touch | Lift, release and landing |
| --- | --- | --- |
| Humanoid | Follow the touch with the eyes, tilt the head or raise a hand. | Hang from the shoulders, spread the arms on release, then bend the knees under the hips. See [articulation](articulation.md) for joint tracks. |
| Quadruped | Lift the muzzle and soften the eyes, ears or tail. | Let the front paws dangle, tuck the hind legs, reach and absorb contact through the chest. See [six aligned poses](quadruped.md). |
| Fruit, vegetable or soft blob | Lean a leaf or stem into the touch and change expression. | Match the material. Jelly compresses and rebounds. A hard shell can tilt while its accessory settles. |
| Winged or long-tailed creature | Use its own expressive features. | Stagger torso, wing tips and tail. Give suspension, falling and load-bearing distinct silhouettes. |

Use one transparent canvas and scale. Align grounded poses at the feet and held poses at the pickup point. Review limbs and edges at display size before declaring the clips. This performance.json describes a pear with two finished actions. Frame paths are relative to this file, and a PNG may be reused.

```json
{
  "id": "little-pear",
  "bodyType": "jelly",
  "clips": {
    "idle": {"frameMs": 400, "loop": true, "frames": ["stand.png", "blink.png"]},
    "nuzzle": {"frameMs": 160, "loop": false, "frames": ["look-up.png", "smile.png", "stand.png"]}
  },
  "events": {"pet.tap": "nuzzle"}
}
```

```sh
python3 pet.py create "Little Pear" --image art/stand.png --performance art/performance.json --language en --html-only --output delivery
```

Bind pet.grab to a finished held loop, pet.release to the release clip, and release.complete to the landing clip. Bind agent.completed for a task completion reaction. Omit unfinished clips and their bindings. Portrait-only characters can use empty clips and events objects. For already compiled quadruped drawings, clips can also be a relative filename such as "build/clips.json".

Open the returned preview. Click, hold, drag and release, checking recovery and the motion menu. The package path contains an editable standalone JSON with embedded PNGs, body type, actions and event bindings. Export pet HTML and repeat the gestures with the network disconnected. Check that the menu matches the JSON and all advertised clips play.
