# Four-legged pickup animation

Start from the animal’s build. Describe its chest depth, belly clearance, paw width, muzzle, ears, tail and one recognizable accessory. Keep the same individual in every pose. A corgi has a low long body and broad short legs. A Maine Coon has a deeper coat, larger paws and a plume tail; give the fur room without stretching the legs. Preserve a supplied design when requested.

Generate a transparent sheet of six separate **whole animals**, three columns by two rows. Use one camera, direction, head size, palette and accessory placement, clear gutters and no ground shadow. Ask for soft continuous shoulders and haunches, near and far paws at different depths and a readable silhouette at desktop size. Use the following row-major drawing order.

| PNG stem | Drawing |
| --- | --- |
| stand | Relaxed stance on four feet. |
| dangle | Suspended torso, loose forepaws, softly flexed hind hocks. |
| swing | Same hanging attachment point, alternate paw and tail swing. |
| reach | Just released, forepaws reach for the floor, hind legs tuck. |
| contact | Forepaws take weight while the hindquarters descend. |
| crouch | All paws planted, shoulders and haunches compress. |

Review all six at once. Regenerate a faulty pose if feet merge, joints kink, markings drift or a pose duplicates another. Isolate each silhouette including ears, tail and accessories. Remove residual background alpha while preserving fur edges. Use one scale factor across all six PNGs, a common transparent canvas (320 × 310 is a working example) and consistent horizontal shoulder placement. Align supporting paws in stand/contact/crouch to one floor; align the upper torso in the hanging pair. Keep a wide tail from shifting the face sideways when crops change.

From the installed skill directory, run the following with your own paths. The first command embeds the six PNGs and builds the pickup state machine. It loops the two held drawings, plays reach on release, then contact and crouch before restoring stand.

```sh
python3 quadruped.py poses build
python3 pet.py create "Momo" --image poses/stand.png --html-only --output preview
python3 pet.py install-module UUID build/pickup.json --module-id articulated-pickup --version 1 --clips build/clips.json
```

Use the UUID from create and open the preview returned by install-module. For an existing pet use its UUID; install-module preserves existing clips and reports conflicts. Export the standalone HTML, disconnect the network, hold and drag, release, then grab again during landing. Check that paws stay grounded and both loops resume cleanly.

For a petting reaction, optionally add notice.png and nuzzle.png alongside stand.png. Show attention in the first drawing, then a distinct facial expression with a small ear, cheek, paw or tail movement. Match the standing scale and planted paws. The compiler includes these drawings as the pet clip, which returns to stand after the reaction.
