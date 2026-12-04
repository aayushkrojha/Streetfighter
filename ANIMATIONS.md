# MAC Kombat — animation design

Approved 4 Dec 2026. The game uses **9 required pose images per character** and holds each image for the frame counts below (60 fps). Optional extra frames make motion smoother. Each one is used automatically once it's listed in `assets/manifest.json` (see the bottom of this file). For ready-to-paste sprite-sheet prompts for every character, see [SPRITE-SHEET-PROMPTS.md](SPRITE-SHEET-PROMPTS.md).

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

### Characters (`[CHARACTER]` text), from the team's character design table

| id | Name | `[CHARACTER]` |
|---|---|---|
| `prashant` | Prashant-san | Young Indian man, fair skin, medium height, medium build with a noticeable belly, spiky black hair, clean-shaven. Red polo shirt with the collar raised, dark purple trousers, blue-and-white sneakers, ID card on a lanyard. |
| `raval` | Raval-San | Middle-aged Indian man, brown skin, medium-short height, heavy/fat build with a round face, short black hair, black sunglasses. Red-and-black checked shirt, dark trousers, black shoes, heavy wristwatch, ID card on a lanyard. |
| `milind` | Milind-San | Middle-aged Indian man, fair skin, moderately tall, normal build, voluminous dark hair, rounded face, clean-shaven. Light-blue button-down shirt (no blazer), beige trousers, brown formal shoes, ID card on a lanyard. |
| `shantanu` | Shantanu-San | Young Indian man, dark complexion, medium height, slim, short black hair. Black hoodie, headphones around the neck, dark blue jeans, black-and-white sneakers, ID card on a lanyard. |
| `areeb` | Areeb-San | Young Indian man, fair skin, medium height, normal build, full black hair, thick beard and moustache. Olive-green shirt with rolled sleeves, dark trousers, brown shoes, wristwatch, ID card on a lanyard. |
| `soumya` | Soumya-San | Young Indian woman, wheatish skin, very short and slim, black hair in a ponytail. Pink top under a blue denim jacket, dark jeans, pink-and-white sneakers, ID card on a lanyard. |
| `aayush` | Aayush-San | Young Indian man, wheatish skin, medium height, medium-slight build, short black hair, beard and moustache. Maroon collared shirt, beige trousers, maroon-and-white sneakers, ID card on a lanyard. |
| `itishree` | Itishree-San | Young Indian woman, wheatish skin, very short and chubby, black hair in a bun. Yellow embroidered kurti, cream salwar trousers, flat shoes, ID card on a lanyard. |

## Faster: all 8 poses in one image (sprite sheet)

Attach the character's `-idle.png` and the roster image, then paste this with their `[CHARACTER]` line at the end. Send the sheet to Claude, who splits it into the 8 named files.

> Sprite sheet of the attached character for a 16-bit arcade fighting game. ONE character only (identical face, hair, body shape, clothes and colours to the attached sprite), drawn 8 times in a grid of 4 columns × 2 rows, every pose full body from head to shoes, side view facing RIGHT, same size in every cell, feet on the same baseline in each row, clear magenta space between poses so they don't touch.
> Top row, left to right: 1) walking forward mid-stride, fists up; 2) jumping in the air with knees tucked to the chest; 3) crouching low with fists up; 4) straight punch with the arm fully extended to the right.
> Bottom row, left to right: 5) high kick with the front leg fully extended to the right at waist height; 6) getting hit, recoiling backwards with eyes shut and arms flung out; 7) knocked out, lying flat on the back, eyes as X marks; 8) victory pose, one fist raised high, big grin.
> Pixel art matching the attached roster image: crisp pixels, dark outlines, detailed shading. Solid flat pure magenta #FF00FF background everywhere, no floor, no shadows, no grid lines, no text, no labels. Landscape 3:2 image.
> Character: [CHARACTER]

## Using optional frames

After uploading any optional images, list them in `assets/manifest.json`:

```json
{ "fighters": { "prashant": ["idle2", "punch_windup", "kick_chamber"] } }
```

Required poses don't need to be listed.
