# Petit Français

A picture-and-voice app that helps a 3-year-old learn the French he needs at *école maternelle*. There is almost no text to read: he taps pictures, hears clear recorded voices, and plays short games.

## What's inside

- **Je dis (20)**: what he needs to be able to say (Bonjour, J'ai soif, Je peux aller aux toilettes ?…)
- **Avec les copains (13)**: playing with friends and feelings (Tu veux jouer avec moi ?, À mon tour !, Je suis triste…)
- **La maîtresse dit (20)**: what he needs to understand (Assieds-toi, Mets-toi en rang, Lave-toi les mains…)
- **En classe (12)**: more of the teacher's words (On chante !, Ferme les yeux, Mouche ton nez…)
- **Mon école (17)**: people, places and things at school (la maîtresse, l'ATSEM, la cour, le toboggan…)
- **Les couleurs (8)** and **Je compte (1–8)**
- **Le grand jeu**: a quiz mixing every phrase.
- **Bouge avec Poussin**: a movement game with 16 commands (Saute !, Tourne !, Vole comme un oiseau !…).
- Each phrase has its own illustrated scene showing the same little boy and the same maîtresse.
- **One voice, calm rewards:** every phrase is read by the same young voice. There's no spoken praise: a right answer gets a small sound and a dancing chick, and confetti is kept for the end of a game. After two mistakes the right picture lights up.
- **Fais-le:** in “La maîtresse dit” and “En classe” he hears an instruction, acts it out, and only then sees the picture.
- **Missions:** every game ends with something to do for real with an adult, away from the screen.
- **Family language:** the globe button adds a small translation for the parent under the French: Arabic, Turkish, Portuguese, Spanish, English, Ukrainian, Russian, Romanian, Dari or Chinese. The child always hears French. The translations are machine-written and still need a native speaker's check.
- **Story:** « J'arrive à l'école », seven scenes with no right or wrong answer: he listens, does a gesture, and turns the page. The text is in the `/*STORY*/` block.
- **Phone or computer:** asked on the first visit, remembered, and changeable in the settings. The computer version has a wide layout and keyboard keys: left/right to turn pages and to answer (with 3 or 4 pictures they move a frame and Enter picks), space to listen again, Escape to go back.
- **Short sessions:** 5 minutes by default (10 or no limit in the Parents panel). Poussin says goodbye at the end of the current game; an adult can hold a button for 2 seconds to go on, and a 30-minute break starts a new session.
- **Smart games:** each phrase remembers how well he knows it. Known phrases come back less often, mistakes come back 2 questions later, and the same phrase is never asked twice in a row (even across games).
- The **Plein écran** button hides the browser bars (on iPhone: Share → Add to Home Screen).
- The Parents panel sets the speed, the number of pictures per question, and whether to show the written word.

## Run it

It's a static site, so open `index.html` through any web server, for example:

```bash
python -m http.server 8765
```

Then go to http://localhost:8765. It also works on GitHub Pages: in Settings → Pages, deploy from the `main` branch.

## Files

| Path | What |
|---|---|
| `guide.html` | A short guide in French for parents and teachers. |
| `manifest.json` | Lets it be added to a phone's home screen and open full screen. |
| `petit-francais.html` | The whole app (HTML, CSS and JS in one file). Phrases are in the `/*DATA*/` block. |
| `scene/` | Illustrated scenes, one per phrase (generated with ChatGPT, cropped to 400×400). |
| `art/` | Mascot, icons and scenery, drawn with ChatGPT and cut from transparent sheets with `tools/cut_icons.py`. |
| `lang/` | Translations for the parents, one file per language, written by `tools/translations.py`. |
| `fonts/` | Grandstander, served from the site itself so no visitor data goes to Google (SIL Open Font License). |
| `audio/clips.json` | Every recorded clip: a JSON map from phrase to base64 MP3 (Microsoft Edge neural voices). |
| `tools/` | Scripts that rebuild the audio (`gen_audio.py`, needs `pip install edge-tts`), crop 2×2 scene sheets (`crop_grid.py`), cut icon sheets (`cut_icons.py`, both need Pillow) and write the translations (`translations.py`). |

Missions are in the `/*MISSIONS*/` block of `petit-francais.html`: `["spoken text", "picture", "tip for the adult"]`. Re-record the audio after changing one.

## Add or change a phrase

1. Add the item to a category in the `/*DATA*/` block of `petit-francais.html`: `["French text", "", "scene/file.jpg"]`.
2. Add a 400×400 picture in `scene/`.
3. Add its translations in `tools/translations.py` (it stops if one is missing), then run `python tools/translations.py`.
4. After changing pictures, voices or translations, raise `VER` in the page so browsers load the new files.
5. Re-record the audio:

   ```bash
   python tools/gen_audio.py petit-francais.html audio/clips.json
   ```
