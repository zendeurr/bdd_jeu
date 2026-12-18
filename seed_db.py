import os
import pymongo

PERSOS = [
    ("Chevalier", 120, 25, 12), ("Archere", 85, 32, 6), ("Mage", 75, 40, 4),
    ("Paladin", 140, 20, 15), ("Voleur", 90, 30, 7), ("Barbare", 130, 34, 5),
    ("Moine", 100, 27, 9), ("Lancier", 110, 26, 10), ("Necromancien", 80, 36, 5),
    ("Druide", 105, 24, 11),
]

MONSTRES = [
    ("Gobelin", 50, 18, 3), ("Squelette", 60, 20, 5), ("Loup", 55, 24, 2),
    ("Orc", 90, 26, 7), ("Troll", 120, 28, 6), ("Spectre", 70, 25, 9),
    ("Araignee", 45, 22, 2), ("Golem", 110, 22, 12), ("Vampire", 85, 29, 6),
    ("Dragon", 140, 34, 10),
]

# definir les equipements de depart : nom, PV, attaque, defense
EQUIPEMENTS = [
    ("Aucun", 0, 0, 0), ("Epee", 0, 10, 0), ("Bouclier", 0, 0, 8),
    ("Armure", 40, 0, 4), ("Amulette", 25, 4, 2),
]


def creer_document(entite):
    nom, hp, attaque, defense = entite
    return {"name": nom, "hp": hp, "attack": attaque, "defense": defense}


def remplir_collection(collection, entites):
    if collection.count_documents({}) > 0:
        print(f"{collection.name} contient deja des donnees, rien n'est modifie")
        return
    collection.insert_many([creer_document(entite) for entite in entites])
    print(f"{collection.name} : {len(entites)} documents ajoutes")


def main():
    client = pymongo.MongoClient(os.getenv("MONGO_URL"))
    db = client["game_db"]
    remplir_collection(db["characters"], PERSOS)
    remplir_collection(db["monsters"], MONSTRES)
#   remplir la collection equipements
    remplir_collection(db["equipements"], EQUIPEMENTS)
    client.close()


main()