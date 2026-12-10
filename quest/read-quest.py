import os

def load_quest(path):
    try:
        with open(path, "r") as f:
            quest = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("Erreur : fichier introuvable !")
        return []

    return quest

print(load_quest("quest.txt"))