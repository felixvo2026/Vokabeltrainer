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


try:
    with open("stats.json", "r", encoding="utf-8") as file:
        stats = json.load(file)

except FileNotFoundError:
    stats = {}


def highest_streak(streaks, current_streak):

    if len(streaks) == 0:
        return current_streak

    highest = max(streaks)

    if current_streak > highest:
        return current_streak

    return highest



print("Verfügbare Kategorien:")

for kategorie in Kategorien:
    print("-", kategorie)

i = input("\nWelche Kategorie: ").lower()

if i not in Kategorien:
    print("❌ Kategorie nicht gefunden.")
    exit()

vocab = Kategorien[i]


for german in vocab:

    if german not in stats:

        stats[german] = {
            "correct": 0,
            "wrong": 0,
        }



punkte = 0
gefragt = 0

streak = 0
streaks = []

wrong_words = []

items = list(vocab.items())
random.shuffle(items)



index = 0

while index < len(items):

    german, english = items[index]

    correct = stats[german]["correct"]
    wrong = stats[german]["wrong"]

    gesamt = correct + wrong

    if gesamt > 0:
        fehlerquote = wrong / gesamt
    else:
        fehlerquote = 0

    if fehlerquote < 0.3:

        if random.random() < 0.4:
            index += 1
            continue

    elif fehlerquote > 0.5:

        if random.random() < 0.7:
            items.append((german, english))

    gefragt += 1

    richtung = random.randint(1, 2)


    if richtung == 1:

        answer = input(
            f"\nWas heißt '{german}' auf Englisch? ").lower().strip()

        if answer == english:

            print("✅ Richtig!")

            punkte += 1
            stats[german]["correct"] += 1

            streak += 1

        else:

            print(f"❌ Falsch! Richtig ist: {english}")

            stats[german]["wrong"] += 1

            wrong_words.append((german, english))

            if streak != 0:
                streaks.append(streak)

            streak = 0

    else:

        answer = input(
            f"\nWas heißt '{english}' auf Deutsch? "
        ).lower().strip()

        if answer == german:

            print("✅ Richtig!")

            punkte += 1
            stats[german]["correct"] += 1

            streak += 1

        else:

            print(f"❌ Falsch! Richtig ist: {german}")

            stats[german]["wrong"] += 1

            wrong_words.append((german, english))

            if streak != 0:
                streaks.append(streak)

            streak = 0

    index += 1



print("\nERGEBNIS")


if punkte == 0:

    print("😢 Leider alles falsch.")

elif punkte == gefragt:

    print("🏆 Alles richtig!")

else:

    print(f"🏆 Du hast {punkte} von {gefragt} Punkten erreicht!")

print(
    f"🔥 Höchster Streak: "
    f"{highest_streak(streaks, streak)}"
)


if len(wrong_words) > 0:

    print("\nNochmal üben:")

    for german, english in wrong_words:
        print(f"- {german} -> {english}")


print("\nStatistik:")

for word, data in stats.items():

    print(
        f"{word}: "
        f"{data['correct']} richtig, "
        f"{data['wrong']} falsch"
    )


with open("stats.json", "w", encoding="utf-8") as file:

    json.dump(
        stats,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\n💾 Statistik gespeichert.")