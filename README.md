# Sugar Tower website

A one-page website for **Sugar Tower**, a card game about the sugar in drinks.
It has the rules, a small game you can try in the browser, the cards, sugar facts and a printable PDF of the cards.

It is a static site with no build step. Upload the HTML, CSS and JavaScript files as they are.

## What's in the repository

```
index.html                       All the text and structure of the page
css/styles.css                   Colours, fonts and layout
js/demo.js                       The "Try a tower" game
assets/cards/front/*.svg         16 drink cards, drink side
assets/cards/back/*.svg          16 drink cards, sugar side
assets/cards/special/*.svg       3 special cards (SKIP, REVERSE, REFILL)
assets/hero-cards.svg            The three cards at the top of the page
assets/fonts/baloo2-latin.woff2  The Baloo 2 font (Latin characters only)
print/sugar-tower-cards-a4.pdf   Printable card sheets (10 A4 pages, 44 cards)
tools/                           Scripts that rebuild the card pictures and the PDF
```

## View it on your computer

Open `index.html` in a browser. To serve it from an address instead, run this in the repository folder
and open <http://localhost:8000>.

```
python3 -m http.server 8000
```

## Put it online

- **Vercel:** import this repository and leave Framework Preset on "Other". Leave the build command empty.
- **GitHub Pages:** in the repository's Settings > Pages, choose the `main` branch and `/ (root)`.
  On some plans, Pages is not available for private repositories.

Every file path is relative, so the site also works under a sub-path such as `https://<name>.github.io/sugar-tower/`.

## How to change things

| To change | Edit |
| --- | --- |
| The text on the page | `index.html` |
| Colours, text sizes, layout | `css/styles.css` (the colours are together in `:root` at the top) |
| The game's limit (20) and goal (5 cards) | `LIMIT` and `GOAL` in `js/demo.js` |
| The drinks in the game | The buttons in the `data-demo` section of `index.html` (`data-cubes` is the number of sugar cubes) |
| A card's picture, name or sugar cubes | `tools/cards.py`, then rebuild as below |

### Rebuild the card pictures and the print sheets

The cards come from the `DRINKS` and `SPECIALS` lists in `tools/cards.py`. After you change them, run:

```
pip install fonttools uharfbuzz brotli
python3 tools/build.py          # card pictures, the picture at the top, the font
python3 tools/build.py --pdf    # the same, plus the print sheets PDF (needs Chrome or Chromium)
```

Renaming a card renames its picture files too (`Vitamin Drink` becomes `vitamin-drink.svg`).
Update the file paths and names in `index.html` to match, and delete the files with the old name.

The text inside the card pictures is stored as shapes, because a picture file can't use the page's web font.

## The rules in short

- 44 cards: 16 drinks with 2 cards each, and 3 special cards with 4 cards each
- Deal 5 cards each. Hold them so the drinks face you
- On your turn, play one card on the tower and say the total number of sugar cubes
- If the total goes over 20, the tower falls and the player who went over draws 2 cards
- The first player to play every card in their hand wins

## Sources and licence

- Sugar amounts are for 355 ml of each drink, counting 1 sugar cube as about 4 g of sugar.
  Sources: Harvard T.H. Chan School of Public Health, "How Sweet Is It?"; World Health Organization,
  guideline on non-sugar sweeteners (2023).
  Check the numbers against the nutrition labels of real products before you print and hand out the cards.
- The **Baloo 2** font is under the SIL Open Font License 1.1. The full licence is in `assets/fonts/OFL.txt`.
