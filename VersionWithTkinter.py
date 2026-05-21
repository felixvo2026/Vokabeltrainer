import tkinter as tk
import random
import json

Tiere = {
    "hund": "dog",
    "katze": "cat",
    "vogel": "bird",
    "pferd": "horse",
    "kuh": "cow",
    "schaf": "sheep",
    "huhn": "chicken",
    "fisch": "fish",
    "maus": "mouse",
    "bär": "bear",
    "löwe": "lion",
    "tiger": "tiger",
    "affe": "monkey",
    "elefant": "elephant",
    "schlange": "snake",
}

Natur = {
    "baum": "tree",
    "blume": "flower",
    "wald": "forest",
    "berg": "mountain",
    "fluss": "river",
    "meer": "sea",
    "see": "lake",
    "himmel": "sky",
    "sonne": "sun",
    "mond": "moon",
    "stern": "star",
    "wolke": "cloud",
    "wind": "wind",
    "regen": "rain",
    "schnee": "snow",
}

Orte = {
    "haus": "house",
    "wohnung": "apartment",
    "schule": "school",
    "universität": "university",
    "stadt": "city",
    "dorf": "village",
    "park": "park",
    "bahnhof": "train station",
    "flughafen": "airport",
    "krankenhaus": "hospital",
    "restaurant": "restaurant",
    "supermarkt": "supermarket",
    "bibliothek": "library",
    "hotel": "hotel",
    "kirche": "church",
}

Gegenstände = {
    "auto": "car",
    "fahrrad": "bicycle",
    "bus": "bus",
    "buch": "book",
    "stuhl": "chair",
    "tisch": "table",
    "lampe": "lamp",
    "fenster": "window",
    "tür": "door",
    "computer": "computer",
    "handy": "phone",
    "uhr": "clock",
    "tasche": "bag",
    "schlüssel": "key",
    "brille": "glasses",
}

Kleidung = {
    "hose": "pants",
    "shirt": "shirt",
    "jacke": "jacket",
    "schuhe": "shoes",
    "hut": "hat",
    "kleid": "dress",
    "rock": "skirt",
    "pullover": "sweater",
    "socken": "socks",
    "handschuhe": "gloves",
}

Personen = {
    "freund": "friend",
    "familie": "family",
    "mann": "man",
    "frau": "woman",
    "kind": "child",
    "lehrer": "teacher",
    "arzt": "doctor",
    "polizist": "police officer",
    "nachbar": "neighbor",
    "kollege": "colleague",
}

Alltag = {
    "wasser": "water",
    "essen": "food",
    "getränk": "drink",
    "frühstück": "breakfast",
    "mittagessen": "lunch",
    "abendessen": "dinner",
    "tag": "day",
    "nacht": "night",
    "zeit": "time",
    "geld": "money",
    "welt": "world",
    "sprache": "language",
    "weg": "way",
    "arbeit": "work",
}

Verben = {
    "gehen": "to go",
    "kommen": "to come",
    "sehen": "to see",
    "hören": "to hear",
    "sprechen": "to speak",
    "lesen": "to read",
    "schreiben": "to write",
    "lernen": "to learn",
    "machen": "to do",
    "spielen": "to play",
    "schlafen": "to sleep",
    "essen": "to eat",
    "trinken": "to drink",
    "laufen": "to run",
    "fahren": "to drive",
}

Adjektive = {
    "gut": "good",
    "schlecht": "bad",
    "groß": "big",
    "klein": "small",
    "neu": "new",
    "alt": "old",
    "schön": "beautiful",
    "hässlich": "ugly",
    "kalt": "cold",
    "warm": "warm",
    "schnell": "fast",
    "langsam": "slow",
    "stark": "strong",
    "schwach": "weak",
    "glücklich": "happy",
    "traurig": "sad",
}
schnell = {
    "hund" : "dog",
    "schnell" : "fast",
}


Kategorien = {
    "tiere" : Tiere,
    "natur" : Natur,
    "gegenstände" : Gegenstände,
    "kleidung" : Kleidung,
    "personen" : Personen,
    "alltag" : Alltag,
    "verben" : Verben,
    "adjektive" : Adjektive,
    "orte" : Orte,
    "schnell" : schnell,
}

Tiere.update({
    "ziege": "goat",
    "hase": "rabbit",
    "frosch": "frog",
    "krabbe": "crab",
    "wal": "whale",
    "delfin": "dolphin",
    "pinguin": "penguin",
    "eule": "owl",
    "adler": "eagle",
    "fuchs": "fox",
    "wolf": "wolf",
    "krokodil": "crocodile",
    "känguru": "kangaroo",
    "nilpferd": "hippo",
    "zebra": "zebra",
    "giraffe": "giraffe",
    "papagei": "parrot",
    "spinne": "spider",
    "biene": "bee",
    "schmetterling": "butterfly",
})

Natur.update({
    "strand": "beach",
    "insel": "island",
    "höhle": "cave",
    "wiese": "meadow",
    "feld": "field",
    "tal": "valley",
    "vulkan": "volcano",
    "wüste": "desert",
    "dschungel": "jungle",
    "ozean": "ocean",
    "gipfel": "peak",
    "flussufer": "riverbank",
    "regenwald": "rainforest",
    "gewitter": "thunderstorm",
    "nebel": "fog",
})

Orte.update({
    "kino": "cinema",
    "sportplatz": "sports field",
    "spielplatz": "playground",
    "markt": "market",
    "bäckerei": "bakery",
    "museum": "museum",
    "schwimmbad": "swimming pool",
    "polizeistation": "police station",
    "feuerwache": "fire station",
    "post": "post office",
    "bank": "bank",
    "geschäft": "shop",
    "cafè": "cafe",
    "zoo": "zoo",
    "stadion": "stadium",
})

Gegenstände.update({
    "heft": "notebook",
    "stift": "pen",
    "bleistift": "pencil",
    "lineal": "ruler",
    "radiergummi": "eraser",
    "rucksack": "backpack",
    "tablet": "tablet",
    "fernseher": "tv",
    "sofa": "sofa",
    "bett": "bed",
    "kissen": "pillow",
    "decke": "blanket",
    "schrank": "cupboard",
    "messer": "knife",
    "gabel": "fork",
    "löffel": "spoon",
    "teller": "plate",
    "glas": "glass",
})

Kleidung.update({
    "tshirt": "t-shirt",
    "jeans": "jeans",
    "mütze": "cap",
    "schal": "scarf",
    "stiefel": "boots",
    "turnschuhe": "sneakers",
    "anzug": "suit",
    "bluse": "blouse",
    "shorts": "shorts",
    "regenjacke": "rain jacket",
})

Personen.update({
    "onkel": "uncle",
    "tante": "aunt",
    "bruder": "brother",
    "schwester": "sister",
    "großmutter": "grandmother",
    "großvater": "grandfather",
    "trainer": "coach",
    "fahrer": "driver",
    "besucher": "visitor",
    "tourist": "tourist",
})

Alltag.update({
    "frucht": "fruit",
    "gemüse": "vegetable",
    "milch": "milk",
    "brot": "bread",
    "butter": "butter",
    "käse": "cheese",
    "zucker": "sugar",
    "salz": "salt",
    "telefonnummer": "phone number",
    "adresse": "address",
    "minute": "minute",
    "stunde": "hour",
    "woche": "week",
    "monat": "month",
    "jahr": "year",
})

Verben.update({
    "stehen": "to stand",
    "sitzen": "to sit",
    "schwimmen": "to swim",
    "springen": "to jump",
    "klettern": "to climb",
    "schreiben": "to write",
    "öffnen": "to open",
    "schließen": "to close",
    "fragen": "to ask",
    "antworten": "to answer",
    "kaufen": "to buy",
    "verkaufen": "to sell",
    "helfen": "to help",
    "bringen": "to bring",
    "tragen": "to carry",
})

Adjektive.update({
    "freundlich": "friendly",
    "lustig": "funny",
    "ernst": "serious",
    "laut": "loud",
    "leise": "quiet",
    "hell": "bright",
    "dunkel": "dark",
    "teuer": "expensive",
    "billig": "cheap",
    "interessant": "interesting",
    "langweilig": "boring",
})




try:
    with open("stats.json", "r", encoding="utf-8") as file:
        stats = json.load(file)

except FileNotFoundError:
    stats = {}


window = tk.Tk()

window.title("Vokabeltrainer")
window.geometry("800x725")


items = []
current_index = 0

punkte = 0
gefragt = 0

aktuelles_wort = ""
aktuelle_antwort = ""

streak = 0
streaks = []

richtung = 1

def antwort_prüfen(event=None):

    global current_index
    global punkte
    global streak

    answer = eingabe.get().lower().strip()

    if answer == aktuelle_antwort:

        feedback_label.config(text="✅ Richtig!")

        punkte += 1

        stats[aktuelles_wort]["correct"] += 1

        streak += 1

        streak_label.config(text=f"Streak: {streak}")

    else:

        feedback_label.config(
            text=f"❌ Falsch! Richtig ist: {aktuelle_antwort}"
        )

        stats[aktuelles_wort]["wrong"] += 1

        if streak != 0:
            streaks.append(streak)

        streak = 0

    punkte_label.config(text=f"Punkte: {punkte}")

    current_index += 1

    window.after(1000, nächste_frage)


title_label = tk.Label(
    window,
    text="Willkommen zum Vokabeltrainer!",
    font=("Arial", 20)
)

title_label.pack(pady=20)

frage_label = tk.Label(
    window,
    text="Wähle eine Kategorie",
    font=("Arial", 14)
)

frage_label.pack(pady=10)

eingabe = tk.Entry(
    window,
    font=("Arial", 14),
    width=30
)

eingabe.bind("<Return>", antwort_prüfen)

feedback_label = tk.Label(
    window,
    text="",
    font=("Arial", 13)
)

punkte_label = tk.Label(
    window,
    text="Punkte: 0",
    font=("Arial", 12)
)

streak_label = tk.Label(
    window,
    text=f"Streak: {streak}",
    font=("Arial", 12)
)


def nächste_frage():

    global current_index
    global aktuelles_wort
    global aktuelle_antwort
    global richtung
    global gefragt

    if current_index >= len(items):

        frage_label.config(
            text=f"Fertig! {punkte} von {gefragt} richtig!"
        )

        feedback_label.config(text="🏆 Quiz beendet!")
        streak_label.config(text=f"🔥 Höchster Streak: "
                                f"{highest_streak(streaks, streak)}")

        eingabe.pack_forget()
        prüfen_button.pack_forget()

        save_stats()

        return

    german, english = items[current_index]

    aktuelles_wort = german

    gefragt += 1

    richtung = random.randint(1, 2)

    title_label.config(text="Jetzt zählts")

    if richtung == 1:

        frage_label.config(
            text=f"Was heißt '{german}' auf Englisch?"
        )

        aktuelle_antwort = english

    else:

        frage_label.config(
            text=f"Was heißt '{english}' auf Deutsch?"
        )

        aktuelle_antwort = german


    eingabe.delete(0, tk.END)

def highest_streak(streaks, current_streak):

    if len(streaks) == 0:
        return current_streak

    highest = max(streaks)

    if current_streak > highest:
        return current_streak

    return highest



def save_stats():

    with open("stats.json", "w", encoding="utf-8") as file:

        json.dump(
            stats,
            file,
            indent=4,
            ensure_ascii=False
        )

def start_quiz(kategorie):

    global items
    global current_index
    global punkte
    global gefragt

    vocab = Kategorien[kategorie]

    for german in vocab:

        if german not in stats:

            stats[german] = {
                "correct": 0,
                "wrong": 0
            }

    items = list(vocab.items())

    random.shuffle(items)

    current_index = 0
    punkte = 0
    gefragt = 0

    for button in buttons:
        button.pack_forget()

    eingabe.pack(pady=10)

    prüfen_button.pack(pady=10)

    feedback_label.pack(pady=10)

    punkte_label.pack(pady=10)

    streak_label.pack(pady=10)

    nächste_frage()

buttons = []

for kategorie in Kategorien:

    button = tk.Button(
        window,
        text=kategorie.capitalize(),
        width=20,
        height=2,
        font=("Arial", 12),
        command=lambda k=kategorie: start_quiz(k)
    )

    button.pack(pady=5)

    buttons.append(button)

prüfen_button = tk.Button(
    window,
    text="Prüfen",
    font=("Arial", 12),
    command=antwort_prüfen
)


window.mainloop()