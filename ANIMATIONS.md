# MAC Kombat — animation design

Approved 4 Dec 2026. The game uses **9 required pose images per character** and holds each image for the frame counts below (60 fps). Optional extra frames make motion smoother. Each one is used automatically once it's listed in `assets/manifest.json` (see the bottom of this file).

## Moves and timing

| Move | Sequence (image × frames) | Total | Notes |
|---|---|---|---|
| Idle | idle ×30 → idle2 ×30, loop | 1.0 s | Gentle breathing bob added in code |
| Walk | walk ×9 → idle ×5 → walk2 ×9 → idle ×5, loop | 28 f | Moves 1.35 units/frame |
| Jump | duck ×3 → jump (rising) → fall (falling) → duck ×5 on landing | ~0.8 s | ~42 frames airborne |
| Duck | duck (held) | — | Only low attacks hit a ducking fighter |
| Punch | punch_windup ×4 → **punch ×4 (hits)** → punch ×5 → punch_windup ×4 → idle | 17 f | Cyan swoosh while it can hit |
| Kick | kick_chamber ×7 → **kick ×5 (hits)** → kick ×7 → kick_chamber ×6 → idle | 25 f | Swoosh at waist height |
| Duck + punch | duck ×4 → **lowpunch ×4** → lowpunch ×5 → duck | 18 f | Hits low |
| Duck + kick (sweep) | duck ×7 → **sweep ×5** → sweep ×8 → duck | 28 f | Knocks down; long recovery |
| Jump + kick | jump → **airkick ×10** → fall → duck ×5 | — | Once per jump |
| Get hit | hit ×14–18 + white flash | — | Slides back |
| Knocked out | hit ×10 (flying back) → ko (stays down) | — | Monitor drops nearby |
| Victory | win, with a hop loop | — | Quote bubble shows |

**Bold** = the frames where the attack can hit.

## Images per character

| File | Required? | If missing, the game uses |
|---|---|---|
| `idle.png` | ✅ (already in place) | — |
| `walk.png` | ✅ | idle with a bob |
| `jump.png` | ✅ | idle, stretched |
| `duck.png` | ✅ | idle, squashed |
| `punch.png` | ✅ | idle leaning forward + swoosh |
| `kick.png` | ✅ | idle leaning back + swoosh |
| `hit.png` | ✅ | idle tilted back |
| `ko.png` | ✅ | idle rotated flat |
| `win.png` | ✅ | idle with a hop |
| `idle2.png` | optional | idle |
| `walk2.png` | optional | walk |
| `fall.png` | optional | jump |
| `punch_windup.png` | optional | idle |
| `kick_chamber.png` | optional | idle |
| `lowpunch.png` | optional | duck + swoosh |
| `sweep.png` | optional | duck + swoosh |
| `airkick.png` | optional | jump + swoosh |

Required set: 8 new images × 8 characters = **64 images** (idle is done).

## How to make each image

1. Open your image tool. **Attach two images:** the character's current `assets/fighters/<id>/idle.png` (their exact look), and `reference/character-roster-preview.png` (the style).
2. Paste the **pose prompt** below, filling in `[CHARACTER]` from the character list.
3. Save it as the file name shown, in `assets/fighters/<id>/`.
4. Upload it to GitHub. The game picks it up on the next refresh.

### Pose prompt (copy this)

> Same character as the attached sprite: identical face, hair, body shape, clothes, colours and pixel-art style. **[POSE]** Full body from head to shoes, side view facing RIGHT, 16-bit arcade fighting-game pixel art matching the attached roster image: crisp pixels, dark outlines, detailed shading. Solid flat pure magenta #FF00FF background filling the whole image, no floor, no shadow, no text, no other people. Portrait 2:3 image, character centred with a small margin. Character: [CHARACTER]

### `[POSE]` text per file

| File | `[POSE]` |
|---|---|
| `walk.png` | Walking forward mid-stride in a fighting stance, front foot stepping out, fists up. |
| `jump.png` | Jumping straight up in the air, knees tucked up toward the chest, fists up. |
| `duck.png` | Crouching low on bent knees, fists up protecting the face, head lowered. |
| `punch.png` | Throwing a powerful straight punch: punching arm fully extended straight out to the right at shoulder height, other fist guarding the chin, front foot stepped forward, fierce expression. |
| `kick.png` | High front kick: front leg fully extended straight out to the right at waist-to-chest height, balancing on the back leg, arms pulled back for balance. |
| `hit.png` | Getting hit in the face: recoiling backwards, head snapped back, eyes squeezed shut, mouth open, arms flung out. |
| `ko.png` | Knocked out: lying flat on their back on the ground, body horizontal, eyes as cartoon X marks, arms spread. |
| `win.png` | Victory pose: one fist raised high above the head, big grin, other hand on hip. |
| `idle2.png` *(optional)* | Same fighting stance as the attached sprite, but shoulders slightly lower, as if breathing out. |
| `walk2.png` *(optional)* | Walking mid-stride with the BACK foot stepping forward, fists up. |
| `fall.png` *(optional)* | Falling from a jump, legs straightening down for the landing, arms out for balance. |
| `punch_windup.png` *(optional)* | Winding up a punch: punching fist pulled back beside the ear, body twisted, weight on the back foot. |
| `kick_chamber.png` *(optional)* | Chambering a kick: front knee raised high to the chest, foot tucked, leaning back slightly. |
| `lowpunch.png` *(optional)* | Crouching low and punching straight forward at knee height, arm fully extended to the right. |
| `sweep.png` *(optional)* | Crouched very low with one hand on the floor, front leg sweeping out straight along the floor to the right. |
| `airkick.png` *(optional)* | Flying kick in mid-air: one leg extended diagonally down-forward to the right, other knee tucked. |

### Characters (`[CHARACTER]` text), taken from the roster image

| id | Name | `[CHARACTER]` |
|---|---|---|
| `c2` | Prashant-san | Young Indian man with messy spiky dark hair, fierce shouting expression, muscular arms, red polo shirt with a small logo, white ID card on a lanyard, black belt with a gold buckle, loose purple trousers, blue-and-white sneakers. |
| `ballu` | Raval-San | Stocky, chubby middle-aged Indian man with short dark hair, black sunglasses, big grin, round belly, red-and-black checked flannel shirt with rolled sleeves, silver wristwatch, ID lanyard, dark grey-purple trousers, black shoes. |
| `moped` | Milind-San | Tall Indian man with voluminous wavy brown hair and a friendly smile, light-blue button-up shirt with open collar, ID lanyard, brown belt, beige chinos, brown leather shoes. The tallest fighter. |
| `shunutu` | Shantanu-San | Slim young Indian man with dark skin and short messy black hair, charcoal hoodie, silver headphones around the neck, ID lanyard, blue jeans, black-and-white sneakers. |
| `ariib` | Aree-San | Indian man with a full dark beard and wavy dark hair, olive-green shirt with rolled sleeves, wristwatch, ID lanyard, dark brown trousers, brown shoes. |
| `pivotrani` | Soumya-San | Short young Indian woman with long dark hair in a high ponytail, cheerful smile, light-blue denim jacket over a pink top, ID lanyard, dark blue jeans rolled at the ankle, pink sneakers. |
| `aaoosh` | Aayush-San | Indian man with a short beard and swept-back dark hair, maroon shirt with rolled sleeves, ID lanyard, beige trousers, maroon-and-white sneakers. |
| `iti` | Itishree-San | Short, chubby young Indian woman with hair in a neat bun, big happy smile, yellow kurti with white embroidery, ID lanyard, white salwar, brown flat sandals. |

## Using optional frames

After uploading any optional images, list them in `assets/manifest.json`:

```json
{ "fighters": { "c2": ["idle2", "punch_windup", "kick_chamber"] } }
```

Required poses don't need to be listed.
