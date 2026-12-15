# Cape bird flashcards

A photo flashcard quiz for learning to identify 176 birds of the Western Cape, South Africa, from fynbos endemics to waterbirds and raptors.

Each card shows a perched photo plus an in-flight or second view, with five name choices and look-alike distractors.

## Features

- **Decks:** All, Fynbos & endemics, Garden, Wetland & coast, Raptors & owls, Mountain & karoo
- **Levels:** Easy, Look-alikes, Expert
- **Spaced repetition** (Leitner boxes), with confusion tracking
- **Retirement:** a bird leaves the quiz after 3 correct answers; bring it back from the Progress tab
- Field guide, progress view and photo credits
- Progress is saved in the browser's `localStorage` (key `capebirds.v1`), so it stays on that device and browser

## Run it

It is a static site with no build step and no dependencies. Open `index.html` in a browser, or serve the folder:

```sh
python3 -m http.server
```

## Editing the bird list

The species data lives in `src/data.json` and the page layout in `src/template.html`. After editing either, regenerate `index.html`:

```sh
python3 build.py
```

Images are in `img/`, named `{i}a.jpg` (main photo) and `{i}b.jpg` (flight or second view), where `i` is the species index in `data.json`.

## Photo credits and licences

All photos are research-grade observations from [iNaturalist](https://www.inaturalist.org), used under their Creative Commons licences. Each photographer and licence is listed in the app's Credits tab and in `src/data.json`. Some photos are CC BY-NC (non-commercial), so swap those out before any commercial use. The photos remain under their original licences, not under any licence of this repository's code.
