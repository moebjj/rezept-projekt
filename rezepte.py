rezepte = [
    {
        "name": "Butter Chicken",
        "zutaten": ["Hähnchenbrust", "Rote Zwiebel", "Tomaten", "Knoblauchpaste", "Ingwerpaste", "Butter", "Sahne", "Cashews", "Garam Masala", "Chillipulver", "Zucker", "Essig", "Kasoori Methi", "Wasser", "Salz"]
    },
    {
        "name": "Halal Cart-Style Chicken Bowl",
        "zutaten": ["Hähnchenbrust", "Basmati Reis", "Joghurt", "Mayo", "Knoblauchpulver", "Zitrone", "Gurken", "Tomaten", "Salat", "Frühlingszwiebel", "Gemüsebrühe", "Arabisches Siebengewürz", "Oregano", "Cumin", "Koriander gemahlen", "Turmeric", "Salz", "Pfeffer"]
    },
    {
        "name": "Mujaddara mit Reis",
        "zutaten": ["Reis", "Grüne Linsen", "Zwiebel", "Olivenöl", "Wasser", "Salz"]
    },
    {
        "name": "Mujaddara mit Bulgur",
        "zutaten": ["Bulgur", "Braune Linsen", "Rote Zwiebel", "Zwiebel", "Cumin", "Salz"]
    }
]

def bereinige(text):
    return text.strip().lower()

def finde_kochbare_rezepte(rezepte, zuhause):
    zuhause_bereinigt = [bereinige(zutat) for zutat in zuhause]
    
    for rezept in rezepte:
        fehlende_zutaten = []
        for zutat in rezept["zutaten"]:
            if bereinige(zutat) not in zuhause_bereinigt:
                fehlende_zutaten.append(zutat)
        
        if len(fehlende_zutaten) == 0:
            print(rezept["name"], "- KOMPLETT KOCHBAR")
        else:
            print(rezept["name"], "- es fehlt:", fehlende_zutaten)

zutaten_eingabe = input("Was hast du zuhause? (Zutaten mit Komma trennen): ")
zuhause = zutaten_eingabe.split(",")

finde_kochbare_rezepte(rezepte, zuhause)