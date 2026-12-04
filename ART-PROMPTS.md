# MAC Kombat — art prompt pack

Use these prompts in the image tool that made your reference picture (ChatGPT image, Gemini, Midjourney or similar). Save each image with the exact file name shown, upload it to the repo in that folder, and refresh the game. Each image you add replaces the built-in drawing for that item. Anything you haven't made yet stays as the built-in art, so you can add images one at a time.

```
assets/stages/conference.png
assets/stages/pantry.png
assets/fighters/<id>/idle.png  walk.png  jump.png  duck.png  punch.png  kick.png  hit.png  ko.png  win.png
assets/fighters/<id>/portrait.png
```

Fighter ids: `c2`, `ballu`, `moped`, `shunutu`, `ariib`, `pivotrani`, `aaoosh`, `iti` (lowercase).

---

## 0. Golden rules (read once)

1. **Always attach your reference image** (the office fight scene) and say "match the art style of the attached image exactly". This matters more than any wording.
2. **Make a fighter's `idle.png` first.** For every other pose of that fighter, attach *their idle image* (plus the style reference) and say "same character, same face, same clothes, same colours".
3. **Backgrounds for fighters must be flat pure magenta `#FF00FF`.** No floor, no shadow, no gradient, no text. The game cuts the magenta out automatically.
4. **One character, full body, facing RIGHT, in every fighter image.** The game flips them to face left.
5. **Make fighter images portrait, about 2:3** (for example 1024×1536). Leave a little magenta margin around the figure.
6. **No text anywhere**, except on the stages if you want a small "MAC-DIVISION" sign. The game draws all bars, names, the timer and the score itself.
7. If a result looks wrong, regenerate. Don't fix it in the game.

---

## 1. Style block (paste at the end of EVERY prompt)

> **Style:** 16-bit arcade fighting game pixel art, exactly like a 1990s Neo-Geo / SNES fighting game, matching the attached reference image. Detailed hand-placed pixels, 4–6 shading tones per colour, dark 1-pixel outlines, crisp hard pixel edges, no blur, no anti-aliasing, no painterly or 3D look. Vibrant saturated colours. Night-office lighting: cool cyan/purple rim light from the left, warm amber fill from the right.

---

## 2. Stages

### 2a. `assets/stages/conference.png` (landscape 3:2, e.g. 1536×1024)

**Easiest method: edit your reference image.** Upload the reference and use:

> Edit this image: remove BOTH fighters completely and remove ALL text, health bars, timer, portraits, power bars and "ROUND 1". Fill the empty space with the same purple checkered carpet and background details so it looks like the room was never occupied. Keep everything else identical: glass conference room, projector and chart, cheering coworkers, neon ceiling lights, city skyline, plants, filing cabinet, chai trolley. Same size, same pixel-art style.

**From scratch (if the edit doesn't work):**

> Side-view background for a 2D arcade fighting game, wide landscape 3:2, NO characters in the foreground, NO text, NO HUD. Modern Indian corporate office at night. Centre: a glass-walled conference room with a long table, black mesh office chairs, white coffee mugs, and a ceiling projector showing a bar chart and pie chart on a white screen. Behind it, floor-to-ceiling windows with a purple night city skyline full of lit windows. Ceiling: grid tiles with glowing magenta and cyan neon light panels. Behind the glass, 4–5 small coworkers cheering with raised fists: one Sikh man in a purple turban with a beard, one woman clapping, men in office shirts with ID lanyards. Left foreground edge: grey filing cabinet with sticky notes, blue binders on top, a desk with a monitor and office chair, a tall leafy potted plant. Right foreground edge: a steel chai/coffee urn on a wooden trolley with glass jars of snacks and stacks of paper cups, another plant. The lower 30% of the image is an empty purple-and-grey checkered carpet floor with soft reflections. The top 12% is plain ceiling and the bottom 8% is plain carpet, because game UI will cover them. Camera at chest height, flat side view like a fighting-game stage. [STYLE BLOCK]

### 2b. `assets/stages/pantry.png` (landscape 3:2)

> Side-view background for a 2D arcade fighting game, wide landscape 3:2, NO characters in the foreground, NO text except a small sign reading "MAC-DIVISION CHAI CORNER", NO HUD. An Indian office pantry / chai corner in warm golden late-afternoon light. Back wall: green tiled backsplash and cream wall, a big window with a sunset city view, a cork notice board with menus and sticky notes. A long wooden counter across the middle with a steel chai kettle steaming on a small stove, a coffee machine, a microwave, glass jars of biscuits and namkeen, rows of white paper cups and steel tumblers. Behind the counter, 4–5 small coworkers cheering: one raising a chai cup, one clapping, one woman in a kurti laughing. Right side: a tall fridge with magnets and a water cooler. Hanging pendant lamps from the ceiling. The lower 30% of the image is an empty beige-and-cream checkered tile floor with soft reflections. The top 12% is plain wall or ceiling and the bottom 8% is plain floor, because game UI will cover them. Camera at chest height, flat side view like a fighting-game stage. Same art style and level of detail as the attached night-office reference, but with warm daytime colours. [STYLE BLOCK]

---

## 3. Fighters

### 3a. Character prompt template

> Fighting-game character sprite, ONE character, full body from head to shoes, side view facing RIGHT in a 3/4 fighting-game angle, **[POSE]**. Character: **[CHARACTER]**. Wears an office ID card on a blue lanyard. Centred with margin on all sides, feet on an invisible ground line near the bottom. Solid flat pure magenta #FF00FF background filling the entire image, no floor, no shadow, no gradient, no text, no border. Portrait 2:3 image. [STYLE BLOCK]

For poses after idle, start the prompt with:

> Same character as the attached sprite: identical face, hair, body shape, clothes and colours.

### 3b. The 9 poses (`[POSE]` text and file name)

| File | `[POSE]` text |
|---|---|
| `idle.png` | in a fighting stance, knees slightly bent, both fists raised in front of the face, confident expression |
| `walk.png` | walking forward mid-stride in a fighting stance, fists up |
| `jump.png` | jumping in the air with knees tucked up to the chest, fists up (no ground below) |
| `duck.png` | crouching low on both feet, fists up protecting the face |
| `punch.png` | throwing a powerful straight punch forward, punching arm fully extended to the right, other fist guarding the chin, front foot stepping in |
| `kick.png` | high kick forward, front leg fully extended horizontally to the right at chest height, balancing on the back leg, arms back for balance |
| `hit.png` | getting hit: recoiling backwards, head snapped back, eyes squeezed shut, mouth open, arms flung out |
| `ko.png` | knocked out, lying flat on their back on the ground, eyes as cartoon X marks, body horizontal across the image (landscape-ish pose inside the portrait frame is fine) |
| `win.png` | victory pose, one fist raised high in the air, big grin |

Giggly fighters (PivotRani, Iti): add *"giggling with hand near mouth"* to `idle` and *"laughing happily"* to `win`.

### 3c. Characters (`[CHARACTER]` text)

**`c2` — C2** (young, cocky, chubby)
> Young Indian man in his early 20s, light-brown skin, black spiky gelled hair standing straight up, cocky grin, slightly chubby with a small belly pushing out his shirt. Bright red polo shirt with the collar popped up, blue jeans, black belt, white sneakers.

**`ballu` — Ballu** (short, heavy, boss energy)
> Short, fat, middle-aged Indian man in his late 40s, brown skin, balding head with short grey hair on the sides, thick black moustache, black sunglasses, big round belly. Light-blue checked shirt tucked in, brown belt, khaki trousers, brown formal shoes. Wide stocky stance.

**`moped` — Moped** (tall, the hair)
> Tall Indian man in his late 20s, fair skin, big voluminous glossy side-swept black hair (his pride), slightly chubby round face, otherwise medium build. Navy blue blazer over a white shirt with an open collar, grey trousers, brown loafers. Tallest of the cast.

**`shunutu` — Shunutu** (slim, quick, dark-skinned)
> Slim Indian man in his mid 20s, dark brown skin, short neat black hair, focused sharp eyes, medium height, lean athletic build. Black hoodie with white drawstrings, red-and-black headphones around the neck, olive cargo pants, white sneakers.

**`ariib` — Ariib** (slim all-rounder)
> Slim Indian man in his mid 20s, fair skin, neat short black hair with a clean side part, light stubble, medium height. Olive-green shirt with sleeves rolled up to the elbows, dark navy jeans, black smartwatch, black sneakers.

**`pivotrani` — PivotRani** (tiny, slim, giggly)
> Very short, slim young Indian woman in her early 20s, wheatish skin, long black hair in a high bouncy ponytail with a red scrunchie, big cheerful smile, always giggling. Bright yellow kurti with small pink embroidery, worn over blue jeans, white sneakers, small earrings. The shortest of the cast (about 70% of a normal adult's height in the image).

**`aaoosh` — Aaoosh** (chubby, solid)
> Indian man in his mid 20s, medium-fair wheatish skin, short black hair, slightly chubby with a soft round belly, medium height, friendly face. Maroon shirt worn untucked with sleeves rolled to the forearm, beige chinos, white sneakers.

**`iti` — Iti** (tiny, chubby, giggly)
> Very short, slightly chubby young Indian woman in her early 20s, wheatish skin, black hair in a neat bun on top of her head, round cheerful face, always giggling. Pink top under a light-blue denim jacket, blue jeans, white sneakers. One of the shortest in the cast (about 70% of a normal adult's height in the image).

### 3d. Portrait — `assets/fighters/<id>/portrait.png` (square)

Attach the fighter's idle image:

> Fighting-game character-select portrait of the attached character: head and shoulders only, three-quarter view facing right, intense determined expression (giggling for PivotRani and Iti), dramatic purple-and-cyan rim lighting, dark gradient background in their outfit colour, square image, no text, no border. [STYLE BLOCK]

---

## 4. Order of work (and what you'll see)

1. **`conference.png`** (the edit method). Upload it and the whole fight takes on your reference background straight away.
2. **C2 and Ballu**, all 9 poses each. Test a match with them.
3. Portraits for those two.
4. The remaining 6 fighters, then the pantry stage.

**Uploading on GitHub:** in the repo go to **Add file → Upload files**, then drag the PNGs. To put them in a folder, type the path in front of the name, for example `assets/fighters/c2/idle.png`. Press **Commit changes**, and the game updates in about a minute.

You can also send me the images and I'll put them into the repo and check how they look in the game.

## 5. Troubleshooting

- **Pink outline around a fighter:** the background wasn't pure magenta. Regenerate with "pure flat #FF00FF background, no gradient, no anti-aliased edge".
- **A fighter looks too big or too small next to the others:** the game sizes each fighter from their idle image and their height setting, so keep framing similar (full body, small margin) across poses.
- **The face changes between poses:** always attach the idle image and start with "Same character as the attached sprite…". Generate several and pick the closest.
- **The fighter faces left:** add "facing RIGHT, looking to the right side of the image", or flip the image before uploading.
- **Fighters float or sink:** the game lines up the bottom of each image (shoes) with the floor, so crop out any shadow or floor the tool adds.
