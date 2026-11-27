
# Yoruba Dictionary
# 20 Yoruba words, meanings and pronunciations

yoruba_dictionary = {
    "Omi": {
        "Meaning": "Water",
        "Pronunciation": "Oh-mee"
    },
    "Ile": {
        "Meaning": "House",
        "Pronunciation": "Ee-leh"
    },
    "Ewa": {
        "Meaning": "Beauty",
        "Pronunciation": "Eh-wah"
    },
    "Ojo": {
        "Meaning": "Rain",
        "Pronunciation": "Oh-joh"
    },
    "Oorun": {
        "Meaning": "Sun",
        "Pronunciation": "Oh-oh-roon"
    },
    "Iya": {
        "Meaning": "Mother",
        "Pronunciation": "Ee-yah"
    },
    "Baba": {
        "Meaning": "Father",
        "Pronunciation": "Bah-bah"
    },
    "Oko": {
        "Meaning": "Farm",
        "Pronunciation": "Oh-koh"
    },
    "Aja": {
        "Meaning": "Dog",
        "Pronunciation": "Ah-jah"
    },
    "Ologbo": {
        "Meaning": "Cat",
        "Pronunciation": "Oh-loh-gboh"
    },
    "Ounje": {
        "Meaning": "Food",
        "Pronunciation": "Oon-jeh"
    },
    "Owo": {
        "Meaning": "Money",
        "Pronunciation": "Oh-woh"
    },
    "Ile-iwe": {
        "Meaning": "School",
        "Pronunciation": "Ee-leh-ee-weh"
    },
    "Ore": {
        "Meaning": "Friend",
        "Pronunciation": "Oh-reh"
    },
    "Omo": {
        "Meaning": "Child",
        "Pronunciation": "Oh-moh"
    },
    "Oke": {
        "Meaning": "Mountain",
        "Pronunciation": "Oh-keh"
    },
    "Ina": {
        "Meaning": "Fire",
        "Pronunciation": "Ee-nah"
    },
    "Oju": {
        "Meaning": "Eye",
        "Pronunciation": "Oh-joo"
    },
    "Igi": {
        "Meaning": "Tree",
        "Pronunciation": "Ee-gee"
    },
    "Oru": {
        "Meaning": "Night",
        "Pronunciation": "Oh-roo"
    }
}

# Display the dictionary
print("WELCOME TO YORUBA DICTIONARY")
print("--------------------------------")

for word, details in yoruba_dictionary.items():
    print("\nYoruba Word:", word)
    print("Meaning:", details["Meaning"])
    print("Pronunciation:", details["Pronunciation"])
