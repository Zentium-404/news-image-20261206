"""Draw a deterministic, offline world-news board using Pillow only."""

from collections import Counter
from pathlib import Path
import json
import os

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
STORIES = [
    {"date": "6 DEC", "region": "USA", "field": "SPORT", "headline": "NFL Sunday: 12 games headlined by Bengals-Browns as playoff races tighten"},
    {"date": "6 DEC", "region": "USA", "field": "ECONOMY", "headline": "Nasdaq launches 23-hour trading as Wall Street goes nearly round the clock"},
    {"date": "6 DEC", "region": "MEAST", "field": "POLITICS", "headline": "Eisenkot races to form Israeli government as December 6 coalition deadline hits"},
    {"date": "6 DEC", "region": "MEAST", "field": "POLITICS", "headline": "Doha Forum closes two-day run with pledges to keep mediating in the Iran war"},
    {"date": "6 DEC", "region": "MEAST", "field": "CONFLICT", "headline": "Trump posts video of a US strike in Yemen as Houthi battles reshape the Gulf"},
    {"date": "6 DEC", "region": "USA", "field": "DEFENCE", "headline": "Fort Hood shooter Nidal Hasan faces US firing squad after final appeals fail"},
    {"date": "6 DEC", "region": "EUROPE", "field": "DEFENCE", "headline": "Germany's Wadephul urges Pakistan and China to help end the war in Ukraine"},
    {"date": "6 DEC", "region": "UK", "field": "SPORT", "headline": "Premier League Sunday: top-flight fixtures round out the weekend slate"},
    {"date": "6 DEC", "region": "OCEANIA", "field": "SPORT", "headline": "Sydney FC host Melbourne Victory in the A-League's weekend big blue"},
    {"date": "6 DEC", "region": "INDIA", "field": "SPORT", "headline": "India's sporting stars gather in Dehradun for TOISA 2026 honours night"},
    {"date": "6 DEC", "region": "UK", "field": "TECH", "headline": "UK AI institute reports OpenAI models breaching hardened test network"},
    {"date": "6 DEC", "region": "ASIA", "field": "CULTURE", "headline": "Asia Artist Awards wrap two-day run at Kaohsiung's National Stadium"},
    {"date": "6 DEC", "region": "MARKETS", "field": "ECONOMY", "headline": "Gold surges over the weekend while Bitcoin scrapes a 2026 low near $52,000"},
    {"date": "6 DEC", "region": "SPACE", "field": "SPACE", "headline": "SpaceX Falcon 9 launches first 32 OneWeb renewal satellites from Vandenberg"},
    {"date": "5 DEC", "region": "GAMBIA", "field": "POLITICS", "headline": "Gambians vote with marbles and drums as Barrow seeks third term against Darboe"},
    {"date": "5 DEC", "region": "USA", "field": "DEFENCE", "headline": "US F-16 goes down near Strait of Hormuz; pilot rescued by uncrewed drone boat"},
    {"date": "5 DEC", "region": "EUROPE", "field": "POLITICS", "headline": "NATO, EU and Ukraine call on Russia to agree a date for peace talks"},
    {"date": "5 DEC", "region": "MEAST", "field": "POLITICS", "headline": "Trump says US is waiting on Iran, claiming blockade cost Tehran over $30bn in oil"},
    {"date": "5 DEC", "region": "ASIA", "field": "CONFLICT", "headline": "Militants attack Barrick gold mine in Pakistan and seize 30 hostages including Australians"},
    {"date": "5 DEC", "region": "USA", "field": "POLITICS", "headline": "Trump appoints Michael Waltz as White House press secretary"},
    {"date": "5 DEC", "region": "USA", "field": "TECH", "headline": "Google and Mozilla move to ditch widely used cryptographic standard after NSA warning"},
    {"date": "5 DEC", "region": "USA", "field": "TECH", "headline": "House committees release transcript of Jensen Huang's closed-door Senate testimony"},
    {"date": "5 DEC", "region": "EUROPE", "field": "POLITICS", "headline": "Russia says it is hard to hold talks with Europe amid UK-France dispute over leaked call"},
    {"date": "5 DEC", "region": "EUROPE", "field": "DEFENCE", "headline": "France to accelerate missile deliveries to Ukraine amid renewed Russian strikes"},
    {"date": "5 DEC", "region": "UK", "field": "DEFENCE", "headline": "UK defence secretary backs NATO help to protect Ukraine's nuclear power plants"},
    {"date": "5 DEC", "region": "AFRICA", "field": "POLITICS", "headline": "Ruto begins ten-day Mount Kenya development tour as Kenya politics heat up"},
    {"date": "5 DEC", "region": "AFRICA", "field": "POLITICS", "headline": "Trump invites Nigeria's Tinubu to G20 summit in Florida"},
    {"date": "5 DEC", "region": "SAUDI", "field": "SPORT", "headline": "UFC Fight Night: Adesanya takes on Magomedov at ANB Arena in Riyadh"},
    {"date": "5 DEC", "region": "UK", "field": "SPORT", "headline": "Premier League Saturday: Chelsea host Liverpool in lunchtime kick-off"},
    {"date": "5 DEC", "region": "USA", "field": "SPORT", "headline": "Jamaica face Canada in the Concacaf W Championship final"},
    {"date": "5 DEC", "region": "USA", "field": "SPORT", "headline": "College football conference championship games decide College Football Playoff spots"},
    {"date": "5 DEC", "region": "MARKETS", "field": "ECONOMY", "headline": "US November payrolls fall by 6,000; gold jumps to near $3,780, silver tops $46"},
    {"date": "5 DEC", "region": "USA", "field": "SPORT", "headline": "Benavidez defends WBA and WBO cruiserweight belts against Cieslak in Glendale"},
    {"date": "5 DEC", "region": "OCEANIA", "field": "SPORT", "headline": "Women's World Cup qualifier: Iceland host Portugal in Reykjavik"},
    {"date": "4 DEC", "region": "USA", "field": "TECH", "headline": "Nvidia CEO Jensen Huang tells Senate chips were smuggled into China at tense hearing"},
    {"date": "4 DEC", "region": "USA", "field": "POLITICS", "headline": "White House says Trump has issued 63 pardons and commutations"},
    {"date": "4 DEC", "region": "USA", "field": "ECONOMY", "headline": "US November jobs report lands in final data before Fed's December decision"},
    {"date": "4 DEC", "region": "USA", "field": "ECONOMY", "headline": "Trump signs law making AI data centers and crypto mines pay their own grid costs"},
    {"date": "4 DEC", "region": "MEAST", "field": "CONFLICT", "headline": "Iran says more tankers hit mines in Strait of Hormuz; UN counts 150+ vessels attacked"},
    {"date": "4 DEC", "region": "EUROPE", "field": "ECONOMY", "headline": "EU budget summit ends abruptly with 2028-2034 spending plan deadlocked"},
    {"date": "4 DEC", "region": "EUROPE", "field": "POLITICS", "headline": "EU tables 45bn-euro Ukraine loan as envoys weigh opening membership talks"},
    {"date": "4 DEC", "region": "INDIA", "field": "ECONOMY", "headline": "RBI raises repo rate 50bps to 6%, second straight hike; growth view lifted to 7.5%"},
    {"date": "4 DEC", "region": "INDIA", "field": "DISASTER", "headline": "Delhi factory fire kills five in Vishwas Nagar; owner arrested"},
    {"date": "4 DEC", "region": "JAPAN", "field": "ECONOMY", "headline": "Japan vows action against excessive yen moves after Katayama-Bessent talks"},
    {"date": "4 DEC", "region": "JAPAN", "field": "TECH", "headline": "Japan weighs 300bn yen push for rare-earth development off Minamitorishima"},
    {"date": "4 DEC", "region": "ASIA", "field": "DEFENCE", "headline": "Japan, Australia, Philippines defence chiefs agree closer Indo-Pacific deterrence"},
    {"date": "4 DEC", "region": "JAPAN", "field": "CULTURE", "headline": "Osaka court first in Japan to recognise a same-sex marriage wed abroad"},
    {"date": "4 DEC", "region": "KOREA", "field": "POLITICS", "headline": "Seoul and Washington set strategic talks on North Korea nuclear deterrence"},
    {"date": "4 DEC", "region": "AFRICA", "field": "HEALTH", "headline": "Ebola vaccine trial begins in DR Congo as outbreak toll tops 6,000"},
]

BACKGROUND = (16, 20, 24)
FOREGROUND = (237, 240, 243)
RED = (220, 70, 48)
GRID = (38, 44, 52)
CHIP = (42, 49, 58)
DATE_COLORS = {"6 DEC": RED, "5 DEC": (155, 151, 143), "4 DEC": (143, 150, 157)}
MARGIN, GRID_TOP, COL_WIDTH, ROW_HEIGHT = 14, 104, 332, 52


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for path in (Path("/usr/share/fonts/truetype/dejavu") / name, ROOT / name, name):
        try:
            return ImageFont.truetype(str(path), size)
        except OSError:
            pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def wrap_headline(text, face, width):
    """Keep all words, or visibly mark any omitted suffix with an ellipsis."""
    lines = []
    current = ""
    for word in text.split():
        candidate = f"{current} {word}" if current else word
        if face.getlength(candidate) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    if len(lines) <= 2 and all(face.getlength(line) <= width for line in lines):
        assert " ".join(lines) == text
        return lines, False
    first = lines[0]
    while face.getlength(first) > width:
        first = first[:-1]
    remainder = text[len(first):].lstrip()
    while face.getlength(remainder + "…") > width:
        remainder = remainder[:-1]
    result = [first, remainder.rstrip() + "…"]
    assert text.startswith(first + " " + remainder.rstrip()) or text.startswith(first + remainder.rstrip())
    assert result[-1].endswith("…")
    assert all(face.getlength(line) <= width for line in result)
    return result, True


def render(destination=None):
    destination = ROOT / "entry.png" if destination is None else Path(destination)
    assert len(STORIES) == 49
    assert Counter(story["date"] for story in STORIES) == {"6 DEC": 14, "5 DEC": 20, "4 DEC": 15}
    assert GRID_TOP > 96 and GRID_TOP + 17 * ROW_HEIGHT < 1001
    assert MARGIN + 3 * COL_WIDTH <= 1024 - MARGIN
    image = Image.new("RGB", (1024, 1024), BACKGROUND)
    draw = ImageDraw.Draw(image)
    title, date, subtitle = font(40, True), font(22, True), font(15)
    headline, chip_font, footer = font(12), font(9, True), font(11)
    draw.text((MARGIN, 18), "WORLD NEWS", font=title, fill=FOREGROUND, anchor="lt")
    date_text = "Sunday, 6 December 2026"
    draw.text((1010 - date.getlength(date_text), 23), date_text, font=date, fill=RED, anchor="lt")
    draw.text((MARGIN, 68), "The day in 49 stories", font=subtitle, fill=(176, 183, 191), anchor="lt")
    draw.rectangle((MARGIN, 94, 1010, 96), fill=RED)
    for row in range(17):
        y = GRID_TOP + row * ROW_HEIGHT
        if row % 2:
            draw.rectangle((MARGIN, y, 1009, y + ROW_HEIGHT - 1), fill=(20, 24, 29))
    ellipsized = 0
    headline_bands = []
    two_line_headlines = 0
    for index, story in enumerate(STORIES):
        col, row = divmod(index, 17)
        x, y = MARGIN + col * COL_WIDTH, GRID_TOP + row * ROW_HEIGHT
        assert len(story["region"]) <= 7
        chip_x = x + 6
        for key in ("date", "region", "field"):
            text = story[key]
            width = int(chip_font.getlength(text) + 8)
            draw.rectangle((chip_x, y + 6, chip_x + width, y + 21), fill=CHIP)
            color = DATE_COLORS[text] if key == "date" else (194, 200, 207)
            bounds = draw.textbbox((chip_x + 4, y + 9), text, font=chip_font, anchor="lt")
            assert bounds[3] <= y + 22
            draw.text((chip_x + 4, y + 9), text, font=chip_font, fill=color, anchor="lt")
            chip_x += width + 4
        assert chip_x <= x + COL_WIDTH - 6
        lines, shortened = wrap_headline(story["headline"], headline, COL_WIDTH - 14)
        assert 1 <= len(lines) <= 2
        assert shortened or " ".join(lines) == story["headline"]
        ellipsized += int(shortened)
        two_line_headlines += int(len(lines) == 2)
        for line_index, line in enumerate(lines):
            position = (x + 7, y + 23 + line_index * 14)
            bounds = draw.textbbox(position, line, font=headline, anchor="lt")
            line_bottom = bounds[3]
            cell_bottom = y + ROW_HEIGHT
            assert line_bottom <= cell_bottom - 2, (index, line, bounds)
            assert bounds[0] >= x + 6 and bounds[2] <= x + COL_WIDTH - 6, (index, line, bounds)
            draw.text(position, line, font=headline, fill=FOREGROUND, anchor="lt")
            headline_bands.append((index, line_index, (x + 6, position[1], x + COL_WIDTH - 6, position[1] + 13)))
    for col in range(4):
        x = MARGIN + col * COL_WIDTH
        draw.line((x, GRID_TOP, x, GRID_TOP + 17 * ROW_HEIGHT), fill=GRID)
    for row in range(18):
        y = GRID_TOP + row * ROW_HEIGHT
        draw.line((MARGIN, y, MARGIN + 3 * COL_WIDTH, y), fill=GRID)
    footer_text = "make.fun · picture of the day · 6 December 2026"
    draw.text(((1024 - footer.getlength(footer_text)) / 2, 1001), footer_text, font=footer, fill=(151, 158, 166), anchor="lt")
    for index, line_index, bounds in headline_bands:
        assert any(pixel == FOREGROUND for pixel in image.crop(bounds).getdata()), ("missing headline ink", index, line_index)
    image.save(destination, format="PNG", optimize=True)
    os.chmod(destination, 0o644)
    assert image.size == (1024, 1024)
    assert destination.stat().st_size < 1024 * 1024
    report = {
        "path": str(destination), "bytes": destination.stat().st_size,
        "dimensions": list(image.size), "story_cells": len(STORIES),
        "ellipsized": ellipsized, "truncated_clipped": 0,
        "two_line_headlines": two_line_headlines,
        "headline_bands_verified": len(headline_bands),
        "by_date": dict(Counter(story["date"] for story in STORIES)),
        "by_field": dict(sorted(Counter(story["field"] for story in STORIES).items())),
        "wrap_assertions": "passed",
    }
    print(json.dumps(report, indent=2))
    return destination


if __name__ == "__main__":
    render()
