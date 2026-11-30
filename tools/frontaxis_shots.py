"""Frontaxis page screenshots, one folder per site language.

Reads the game's release screens (same 25 screens in each of the game's eleven languages,
1950x900 PNG) and writes the ones the page shows as WebP:
    assets/games/frontaxis/<site code>/shot-<n>.webp
plus the hero art (assets/games/frontaxis/key-art.webp) from the game's opening painting.

Run from the repo root (rerun after the game's screens are rebuilt):
    python tools/frontaxis_shots.py [path to the game's build/yayin/dil]

The English page uses /assets/games/frontaxis/en/shot-<n>.webp; each language's dictionary
(tools/i18n/<code>.py) swaps the folder with the entry
    ('/assets/games/frontaxis/en/shot-', '/assets/games/frontaxis/<code>/shot-').
"""
import os, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else 'C:/gd/frontline/build/yayin/dil'
OUT = os.path.join(ROOT, 'assets', 'games', 'frontaxis')

# site language code -> the game's language folder
LANGS = {'en': 'en', 'tr': 'tr', 'es': 'es', 'pt': 'pt_BR', 'de': 'de', 'fr': 'fr',
         'it': 'it', 'ru': 'ru', 'ja': 'ja', 'ko': 'ko', 'zh': 'zh_CN'}
# shot number on the page -> the game's screen
SHOTS = {1: '19_emir_halkasi',   # battle: order ring on a selected unit
         2: '16_brifing',        # operation briefing
         3: '15_sefer_harita',   # campaign: Black Sea Crisis on the theatre map
         4: '13_kariyer',        # career: first rank, first mission
         5: '14_deste',          # army deck
         6: '08_hizli_catisma',  # quick battle setup
         7: '01_menu'}           # main menu: career, campaign, operations
WIDTH = 1400  # 1400x655, shown at up to ~700 CSS px (2x)
# Hero art (same for every language, no lettering): the game's opening painting, cropped to the hero frame
KEY_ART = 'C:/gd/frontline/assets/cutscenes/sahne_1.png'
KEY_SIZE = (1024, 500)


def key_art():
    im = Image.open(KEY_ART).convert('RGB')
    h = round(im.width * KEY_SIZE[1] / KEY_SIZE[0])
    top = round((im.height - h) * 0.65)  # keep the sun and the column, trim more sky than road
    im = im.crop((0, top, im.width, top + h)).resize(KEY_SIZE, Image.LANCZOS)
    im.save(os.path.join(OUT, 'key-art.webp'), 'WEBP', quality=82, method=6)


def main():
    key_art()
    total = 0
    for code, game in LANGS.items():
        os.makedirs(os.path.join(OUT, code), exist_ok=True)
        for n, name in SHOTS.items():
            im = Image.open(os.path.join(SRC, game, name + '.png')).convert('RGB')
            im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS)
            dst = os.path.join(OUT, code, f'shot-{n}.webp')
            im.save(dst, 'WEBP', quality=80, method=6)
            total += os.path.getsize(dst)
        print(code, 'done')
    print(f'{len(LANGS) * len(SHOTS)} files, {total / 1048576:.1f} MB')


if __name__ == '__main__':
    main()
