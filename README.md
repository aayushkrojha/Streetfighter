# MAC Kombat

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
- **Hive Score** is your health.
- **Davidoff** is your power meter. It fills as you land hits (and a little when you get hit). When it's full, your next hit does **double damage**: "DAVIDOFF BREAK!"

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

The game draws every fighter and stage itself. If you add images, it uses them instead:

```
assets/stages/conference.png        landscape 3:2, no fighters, no HUD
assets/stages/pantry.png
assets/fighters/<id>/sheet.png      3×3 grid on flat magenta #FF00FF, all facing right
assets/fighters/<id>/portrait.png   square head-and-shoulders
```

Sprite sheet order, row by row: idle, walk, jump / duck, punch, kick / hit, knocked out (lying), victory.
The magenta background is removed automatically, and each pose is cropped and lined up at the feet.
Any missing file simply falls back to the built-in art.
Sprite sheets only work when the game is served over the web (GitHub Pages), not when the file is opened directly from your computer.

## Debug

Add `?debug=1` to the URL to see the hitboxes.
