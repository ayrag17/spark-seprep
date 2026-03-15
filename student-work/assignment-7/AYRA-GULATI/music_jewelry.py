import random

songs = [
    "Golden by Harry Styles",
    "Diamonds by Rihanna",
    "Bejeweled by Taylor Swift",
    "24K Magic by Bruno Mars",
    "Shine by Years & Years"
]

jewelry = [
    "gold hoops",
    "a diamond necklace",
    "silver rings",
    "a pearl bracelet",
    "a gemstone pendant"
]

moods = [
    "confidence boost",
    "late night drive",
    "getting ready with friends",
    "a chill study session",
    "a night out vibe"
]

song = random.choice(songs)
piece = random.choice(jewelry)
mood = random.choice(moods)

print("🎶 Jewelry Style Soundtrack Generator")
print("--------------------------------------")
print(f"Today's vibe: {mood}")
print(f"Song of the moment: {song}")
print(f"Jewelry to match the vibe: {piece}")
print("--------------------------------------")
print("Go shine!")