#!/usr/bin/env python3
"""Render entry.png: Thursday 3 December 2026 world news as 44 briefs in 4 columns."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
CREAM = (250, 246, 236); INK = (24, 26, 34); RED = (178, 34, 44)
TEAL = (10, 74, 78); GOLD = (176, 116, 18); PLUM = (92, 44, 96); GREEN = (36, 96, 58)
GREY = (92, 92, 96); RULE = (196, 188, 172)
F = "/usr/share/fonts/truetype/"
def font(name, size): return ImageFont.truetype(F + name, size)
SERIF = "dejavu/DejaVuSerif-Bold.ttf"
CB = "noto/NotoSans-CondensedBold.ttf"; CR = "noto/NotoSans-Condensed.ttf"
SB = "noto/NotoSans-Bold.ttf"; SR = "noto/NotoSans-Regular.ttf"

# (place, headline, detail) -- 11 per column, 44 in all
COLS = [
 ("EUROPE AT WAR", RED, [
  ("KYIV, UKRAINE", "Missile hits Kyiv shopping centre, 4 dead", "Obolon roof struck, 7+ wounded; third day of daytime attacks on the capital."),
  ("BLACK SEA", "Russia says it struck 2 cargo ships", "Moscow: both ships southwest of Odesa carried weapons for Ukraine."),
  ("BERLIN, GERMANY", "Germany summons Russian ambassador", "German embassy in Kyiv damaged; Pistorius warns of escalation risk."),
  ("KHARKIV, UKRAINE", "Strike injures nine in Kharkiv", "Mayor Terehov confirms casualties as attacks spread beyond the capital."),
  ("BRUSSELS, BELGIUM", "Rubio warns Ukraine war could spread", "Poland urges missile shootdowns over Ukraine; Kremlin warns back."),
  ("PARIS, FRANCE", "Denmark signs French nuclear pact", "Frederiksen and Macron sign pact; no warheads based on Danish soil."),
  ("OSLO, NORWAY", "Nobel Peace chair ousted", "Labour drops chair Frydnes a week before the ceremony."),
  ("MADRID, SPAIN", "PP and Vox open government talks", "Feijoo meets Abascal; judges close in on outgoing PM Sanchez in a corruption case."),
  ("PARIS, FRANCE", "France to announce 8 new reactors", "Macron says eight large EPR units are coming, citing nuclear power for the AI race."),
  ("BRUSSELS, EU", "EU gas falls 4.5%, storage rule scrapped", "LNG flows rise; EU bought 44% of Russia's LNG exports this year ahead of a ban."),
  ("LONDON, UK", "UK petrol drops 16p, a record fall", "Biggest monthly drop on record, though prices stay above pre-war levels."),
 ]),
 ("MIDDLE EAST", TEAL, [
  ("STRAIT OF HORMUZ", "Tanker hits sea mine, explodes, burns", "IRGC: more tankers mined as US blockade of Iranian shipping goes on."),
  ("JERUSALEM, ISRAEL", "Eisenkot back on track to govern", "Bennett allies defect; government promised by 6 December."),
  ("RIYADH, SAUDI ARABIA", "Houthi missile debris injures four", "Airport and energy sites targeted; four Syrian naval officers died at a Saudi base."),
  ("GAZA", "Floods drown children in tent camps", "Heavy rain flooded 20,000+ tents; a 5- and a 6-year-old drowned, hospitals inundated."),
  ("KIRYAT GAT, ISRAEL", "500 troops for Gaza within 60 days", "US-led international force sets first timeline: Hamas disarmament and aid delivery."),
  ("BEIRUT, LEBANON", "UN: Israel likely committed war crimes", "UN finds grounds in Lebanon, criticises Hezbollah too; US objects."),
  ("WEST BANK", "Pope condemns settler church attacks", "Leo calls attacks racist and anti-Christian; 'holy war' graffiti left on churches."),
  ("DAMASCUS, SYRIA", "Trump clears Syria for US military aid", "Determination marks a sharp US-Syria shift after Assad's fall in 2024."),
  ("THE HAGUE, NETHERLANDS", "Ressa testifies at Duterte ICC trial", "Nobel laureate recounts drug-war killings that began hours after he took office."),
  ("PARIS, FRANCE", "Syrian ex-general extradited to France", "Bassam al-Hassan wanted over the 2013 Ghouta chemical attacks; now in custody."),
  ("DARMSTADT, GERMANY", "Gaia maps billions of stars", "Dormant black holes found, including the nearest to Earth."),
 ]),
 ("AMERICAS + TECH", PLUM, [
  ("WASHINGTON, USA", "Huang: some Nvidia chips smuggled", "Nvidia chief tells Senate he believes chips reached China."),
  ("NEW YORK, USA", "Bitcoin falls 8-10% to near $52,918", "Tech giants urge stronger encryption after NSA warning; gold and cyber shares climb."),
  ("OMAHA, USA", "Warren Buffett dies at 96", "Berkshire chief pledged over 99% of his roughly $158 billion fortune to charity."),
  ("WASHINGTON, USA", "Supreme Court weighs AR-15 bans", "Conservative majority appears inclined to bar state bans on the rifles; ruling later."),
  ("WASHINGTON, USA", "Epstein files bill sent to Trump", "Senate passes transparency act unanimously; victims could sue to force release."),
  ("FORT HOOD, USA", "Army shooter's execution set Saturday", "Nidal Hasan, who killed 13 in 2009, to face firing squad; last-minute appeal filed."),
  ("AUSTIN, USA", "Tesla and SpaceX in merger talks", "CNBC: heated negotiations aim for a deal by Christmas despite shareholder opposition."),
  ("GENEVA, SWITZERLAND", "Strongest El Nino on record to peak", "WMO: peak in December-January, lasting into 2027; November set a heat record."),
  ("TIJUANA, MEXICO", "Record storm floods border cities", "Flash floods in California and Tijuana; hundreds evacuated."),
  ("BUENOS AIRES, ARGENTINA", "Poverty rises to 43.4%", "UCA observatory reports third-quarter jump as the peso slides for a month."),
  ("TOKYO, JAPAN", "Yen weak near 160.87 per dollar", "US 10-year yield at 5.097%; finance chiefs agree to keep coordinating."),
 ]),
 ("ASIA, AFRICA, CULTURE", GREEN, [
  ("KATHMANDU, NEPAL", "Nepal toll rises to 5,366 dead", "3,915 missing since August's glacial flood declared dead so families get certificates."),
  ("NEW DELHI, INDIA", "India expands parliament to 850 seats", "Upper house passes bills from 550 seats, redrawing districts, reserving women's seats."),
  ("JAYAPURA, INDONESIA", "At least 17 killed in Papua unrest", "Arson and clashes after protests; settlers flee the region."),
  ("TIANJIN, CHINA", "Kim Jong Un ends first China state visit", "Xi and Kim agree to deepen cooperation; nuclear status left unmentioned."),
  ("MAURITANIA COAST", "100+ feared dead on migrant boat", "Boat from Senegal ran aground; families say 395 left and only 171 survived."),
  ("KHARTOUM, SUDAN", "UAE withdraws from Sudan peace Quad", "Exit clouds diplomacy on the civil war; drone hit an aid guesthouse in Nyala."),
  ("KINSHASA, DR CONGO", "Congo trials new Ebola vaccine", "Human trials begin during the outbreak; effectiveness not yet known."),
  ("TURKANA, KENYA", "Kenya begins commercial oil output", "Ruto launches production targeting 20,000 barrels a day; Kenya joins oil producers."),
  ("PORT MORESBY, PNG", "PNG rejects Bougainville independence", "Parliament refuses 2019 referendum; Marape offers 15 years of self-government."),
  ("SPOTIFY, GLOBAL", "Bad Bunny tops Wrapped a 5th time", "Record fifth global crown with over 19.5 billion streams in 2026."),
  ("RABAT, MOROCCO", "Hakimi, Chawinga Africa's best", "Morocco's Hakimi keeps men's title; Malawi's Chawinga wins women's player of year."),
 ]),
]

img = Image.new("RGB", (W, H), (205, 216, 222))
d = ImageDraw.Draw(img)
# header
d.rectangle([0, 0, W, 10], fill=RED)
d.text((28, 20), "WORLD NEWS  ·  ONE DAY  ·  44 BRIEFS IN 4 COLUMNS", font=font(SB, 15), fill=RED)
d.text((26, 42), "THE DAY IN BRIEFS", font=font(SERIF, 56), fill=INK)
d.rectangle([716, 18, 996, 104], fill=TEAL)
d.text((732, 26), "DATE CHECK", font=font(SB, 15), fill=(255, 214, 120))
d.text((732, 46), "Thursday", font=font(SERIF, 27), fill=(255, 255, 255))
d.text((732, 76), "3 December 2026", font=font(SB, 20), fill=(255, 255, 255))
d.line([28, 112, 996, 112], fill=INK, width=3)
d.text((28, 118), "Kyiv mall hit  ·  Hormuz tanker mined  ·  Nepal toll 5,366  ·  Huang testifies  ·  Eisenkot revived",
       font=font(CB, 19), fill=INK)

def wrap_px(text, fnt, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# columns
TOP, BOT = 146, 966
COLW, GAP, X0 = 231, 14, 28
n = 0
for ci, (title, color, items) in enumerate(COLS):
    x = X0 + ci * (COLW + GAP)
    dark = ci == 3
    panels = [(246, 224, 210), (252, 250, 244), (224, 218, 242), (16, 52, 58)]
    d.rectangle([x - 4, TOP - 4, x + COLW + 4, BOT + 4], fill=panels[ci])
    d.rectangle([x, TOP, x + COLW, TOP + 28], fill=(255, 214, 120) if dark else color)
    d.text((x + 8, TOP + 5), title, font=font(SB, 15),
           fill=(16, 52, 58) if dark else (255, 255, 255))
    y = TOP + 28
    bh = (BOT - y) / 11
    for place, head, detail in items:
        n += 1
        if n % 11 == 1:  # column lead tinted
            d.rectangle([x, y, x + COLW, y + bh],
                        fill=(28, 76, 82) if dark else (243, 234, 214))
        d.rectangle([x + 2, y + 6, x + 24, y + 28],
                    fill=(255, 214, 120) if dark else color)
        tw = d.textlength(str(n), font=font(SB, 14))
        d.text((x + 13 - tw / 2, y + 8), str(n), font=font(SB, 14),
               fill=(16, 52, 58) if dark else (255, 255, 255))
        d.text((x + 30, y + 2), place, font=font(SB, 11),
               fill=(255, 214, 120) if dark else color)
        hy = y + 15
        for line in wrap_px(head, font(CB, 15), COLW - 32)[:2]:
            d.text((x + 30, hy), line, font=font(CB, 15),
                   fill=(250, 246, 236) if dark else INK); hy += 15
        for line in wrap_px(detail, font(CR, 12), COLW - 32)[:2]:
            d.text((x + 30, hy), line, font=font(CR, 12),
                   fill=(205, 220, 220) if dark else (58, 58, 64)); hy += 12
        d.line([x, y + bh - 1, x + COLW, y + bh - 1],
               fill=(60, 100, 104) if dark else RULE, width=1)
        y += bh
    if ci < 3:
        d.line([x + COLW + GAP / 2, TOP, x + COLW + GAP / 2, BOT], fill=RULE, width=1)

d.line([28, 972, 996, 972], fill=INK, width=2)
d.text((28, 978), "All 44 briefs happened or were first reported on Thursday 3 December 2026.",
       font=font(CB, 16), fill=INK)
d.text((28, 998), "Sources: BBC, Reuters, AP, Al Jazeera, Guardian, CNBC, Spotify and wire reports of the day.",
       font=font(CR, 14), fill=GREY)
assert n == 44, n
img.save("entry.png", optimize=True)
print("entry.png", img.size, n, "briefs")
