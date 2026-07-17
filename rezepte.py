rezepte = [
    {
        "name": "Menemen",
        "zutaten": ["Eier", "Tomaten", "Zwiebeln", "Paprika", "Kreuzkümmel"],
        "zeit_minuten": 25
    },
    {
        "name": "Linsensuppe",
        "zutaten": ["rote Linsen", "Zwiebeln", "Karotten", "Kreuzkümmel", "Zitrone"],
        "zeit_minuten": 35
    },
    {
        "name": "Hähnchen mit Reis",
        "zutaten": ["Hähnchen", "Reis", "Zwiebeln", "Knoblauch", "Paprika"],
        "zeit_minuten": 40
    }
]

zuhause = ["Eier", "Tomaten", "Zwiebeln", "Paprika", "Kreuzkümmel", "Reis", "Knoblauch"]

for rezept in rezepte:
    fehlende_zutaten = []
    for zutat in rezept["zutaten"]:
        if zutat not in zuhause:
            fehlende_zutaten.append(zutat)

    if len(fehlende_zutaten) == 0:
        print(rezept["name"], "- KOMPLETT KOCHBAR")
    else:
        print(rezept["name"], "- es fehlt:", fehlende_zutaten)


