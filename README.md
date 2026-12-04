# MAC-Fighter

A 1990s-style arcade fighting game starring the MAC-Division team. It's a single HTML page that runs in any browser, with no install and no build step.

**Play:** `https://aayushkrojha.github.io/Streetfighter/` (after GitHub Pages is switched on, see below).

## How to play

Each match is one round against the CPU, with a 45-second timer.

| Action | Phone | Keyboard |
|---|---|---|
| Move | D-pad ◀ ▶ | ← → or A D |
| Jump | D-pad ▲ | ↑ or W |
| Duck | D-pad ▼ | ↓ or S |
| Punch | **P** button | J or Z (Enter in menus) |
| Kick | **K** button | K or X |
| Pause | II button | Esc or P |
| Mute | SOUND button | M |

- **Duck + Punch** is a low punch. **Duck + Kick** is a sweep that knocks the opponent down.
- **Jump + Punch/Kick** is an air attack.
- **Block** by walking away from an attack. You still take a small amount of damage.
- **Hive Score** is your health: 5 levels (5 = full, 0 = out). Every clean hit costs half a level, so 10 hits is a KO. Blocked hits cost nothing.
- **Davidoff** is a momentum gauge with 6 segments. Every clean hit moves one segment from the fighter who got hit to the hitter.

## Turn on GitHub Pages (one time)

1. Open the repo on GitHub and go to **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to *Deploy from a branch*, choose **main** and **/ (root)**, then press **Save**.
3. After about a minute, the game is live at `https://aayushkrojha.github.io/Streetfighter/`.

On a phone, use "Add to Home Screen" to open it like an app.

## Add or change teammates

Open `index.html` and find the `ROSTER` list near the top. Copy one entry and change it:

```js
{id:'newperson', name:'NEWPERSON', gender:'male', build:'medium', height:'medium', skin:'wheatish', age:'young',
 hair:'short', top:'#2f6fd9', topD:'#1f4a9a', topL:'#7ab0ff', pants:'#33384a', shoe:'#f2f2f2',
 extras:['glasses'], taunt:'Per my last email.'},
```

- **gender:** `male`, `female`
- **build:** `slim`, `medium`, `chubby`, `fat`. This sets body width and damage.
- **height:** `veryshort`, `short`, `medium`, `tall`. This sets size, speed and reach.
- **skin:** `fair`, `wheatish`, `lightbrown`, `brown`, `dark`
- **age:** `young`, `middle` (greying sides), `senior` (grey hair)
- **hair:** `spiky`, `short`, `volume`, `bald`, `pony`, `bun`, `long`
- **extras:** `shades`, `glasses`, `moustache`, `beard`, `turban`, `headphones`, `collar`, `blazer`, `kurti`, `jacket`, `hoodie`, `checks`, `watch`, `giggly`, `roundface`

Stats come automatically from build and height: short fighters are quicker, big fighters hit harder.

## Drop in generated art (optional)

The game draws every fighter and stage itself. If you add images, it uses them instead. **See [ANIMATIONS.md](ANIMATIONS.md) for the animation design and pose prompts, and [ART-PROMPTS.md](ART-PROMPTS.md) for stages.**

```
assets/stages/conference.jpg|png    landscape 3:2, no fighters, no HUD
assets/stages/pantry.jpg|png        (chai corner)
assets/stages/office.jpg|png        (open office)
assets/fighters/<id>/idle.png       one pose per file, flat magenta #FF00FF background, facing right
   walk.png jump.png duck.png punch.png kick.png hit.png ko.png win.png
assets/fighters/<id>/portrait.png   square head-and-shoulders
```

Instead of separate pose files, you can provide one `sheet.png`: a 3×3 grid in this order, row by row: idle, walk, jump / duck, punch, kick / hit, knocked out (lying), victory.
Only `idle.png` is required. Any missing poses reuse the closest one, and the portrait is cropped from the idle pose if none is given.
Fighters with image art are drawn about 40% bigger, to match arcade proportions.
If a fighter has only `idle.png`, the other moves are posed from it automatically: leaning, crouching, a knocked-out fall, a victory hop, and cyan swooshes for punches and kicks. Adding real pose images makes them proper animations.
When any stage images exist, only stages with images are used.

**Current art:** all 8 fighters have the 8 action poses from the team's sprite sheets (`reference/sheets/`, split with `reference/sheets/split_sheets.py`). The walk pose is also used as the standing pose, so the style matches, and the roster cut-out is kept as `roster-idle.png` and used for portraits. Earlier art: the fighters were cut out of `reference/character-roster-preview.png` and the stages rebuilt from the two reference images (people and HUD removed with AI inpainting).
The magenta background is removed automatically, and each pose is cropped and lined up at the feet.
Any missing file simply falls back to the built-in art.
Sprite sheets only work when the game is served over the web (GitHub Pages), not when the file is opened directly from your computer.

## Debug

Add `?debug=1` to the URL to see the hitboxes.
