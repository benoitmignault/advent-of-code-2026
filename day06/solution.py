"""Advent of Code 2026 - Jour XX.

Template de départ pour chaque jour.

Utilisation :
    python dayXX/solution.py

Déroulement prévu par ce template :
    1. Lire le petit exemple (example.txt) et tester la solution dessus.
       La bonne réponse de l'exemple est connue : elle est dans l'énoncé.
    2. Seulement si l'exemple passe, lire le vrai input (input.txt).
       Sa réponse est inconnue : c'est elle qu'on soumet sur le site.

Organisation du code :
    - read_input() : lit un fichier texte, rien d'autre.
    - parse()      : transforme le texte brut en données utilisables.
    - part1()      : résout la partie 1 à partir des données parsées.
    - part2()      : résout la partie 2 à partir des mêmes données.
    - main()       : orchestre le tout (exemple d'abord, input ensuite).
"""

from pathlib import Path
from math import isqrt

# Dossier où se trouve CE fichier solution.py (ex. : day01/).
# On s'en sert pour ouvrir example.txt / input.txt qui sont à côté,
# peu importe à partir de quel dossier on lance le script.
BASE_DIR = Path(__file__).parent


def read_input(filename: str) -> str:
    """Lit un fichier texte situé dans le même dossier que solution.py.

    Paramètres :
        filename (str) : Nom du fichier à lire, sans chemin.
                         Ex. : "example.txt" ou "input.txt".

    Retour :
        str : Le contenu complet du fichier, sans les espaces ni les
              sauts de ligne au début et à la fin (strip()).

    Exemple :
        >>> texte = read_input("example.txt")
    """
    return (BASE_DIR / filename).read_text(encoding="utf-8").strip()


def parse(data: str) -> dict[int, set[int]]:
    """Transforme le manuel d'instructions en dictionnaire de connexions.

    Chaque ligne du manuel a la forme « nœud-voisin1,voisin2,... ».
    Les connexions ne sont pas directionnelles : chaque fil nommé
    est inscrit des deux côtés (le nœud chez le voisin, et le
    voisin chez le nœud). Les voisins sont rangés dans un ensemble
    pour garantir des liens uniques, même si un fil était nommé
    deux fois dans le manuel.

    Paramètres :
        data (str) : Le texte brut retourné par read_input().

    Retour :
        dict[int, set[int]] : Les connexions de la grille.
            Clé : l'ID d'une lumière.
            Valeur : l'ensemble des IDs de ses voisines.

    Exemple :
        >>> parse("5-7,6,2")
        {5: {2, 6, 7}, 7: {5}, 6: {5}, 2: {5}}
    """
    # Création d'un dictionnaire vide pour stocker les connexions possibles
    connections = {}
    
    # Parcours de chaque ligne pour récupérer les instructions de connexions
    for line in data.splitlines():        
        # On récupère les deux parties de la ligne séparées par un tiret
        parts = line.split("-")
        node = int(parts[0])
        
        # On s'assure que le nœud est bien dans le dictionnaire
        if node not in connections:
            # On initialise un ensemble vide pour chaque nœud afin d'éviter les doublons
            connections[node] = set() # Une simple protection
        
        for text in parts[1].split(","):
           # Un lien potentiel est ajouté à l'ensemble des connexions du nœud
           # Mais ce lien devient aussi une connexion pour le nœud cible, donc on ajoute les deux côtés
           link = int(text)
           
           if link not in connections:
               connections[link] = set()
           
           connections[node].add(link)
           connections[link].add(node)    
    
    return connections


def part1(lines: list[str]) -> int:
    """Résout la partie 1 du puzzle.

    Paramètres :
        lines (list[str]) : Les données déjà parsées par parse().
                            Ce sont soit les lignes de l'exemple,
                            soit les lignes du vrai input : la
                            fonction ne fait aucune différence.

    Retour :
        int : La réponse de la partie 1.
              (Changer le type de retour si le puzzle demande
              autre chose, ex. : une chaîne de caractères.)

    À faire :
        Remplacer le ``return 0`` par le vrai calcul du jour.
    """
    # TODO
    return 0


def part2(lines: list[str]) -> int:
    """Résout la partie 2 du puzzle.

    La partie 2 se débloque seulement après avoir réussi la partie 1
    sur le site. Elle repart des MÊMES données, mais avec une règle
    ou une question différente : on réutilise donc souvent une partie
    du travail de part1(), sans le copier-coller au complet.

    Paramètres :
        lines (list[str]) : Les données déjà parsées par parse(),
                            exactement comme pour part1().

    Retour :
        int : La réponse de la partie 2.

    À faire :
        Remplacer le ``return 0`` par le vrai calcul du jour.
    """
    # TODO
    return 0


def main():
    """Point d'entrée du script : lance l'exemple, puis le vrai input.

    Étapes :
        1. Lit et parse example.txt, puis affiche le résultat de
           part1() (et de part2(), une fois décommentée) pour le
           comparer à la réponse attendue dans l'énoncé.
        2. Lit et parse input.txt, puis affiche les vraies réponses
           à soumettre sur adventofcode.com.

    Paramètres :
        Aucun.

    Retour :
        None : Cette fonction ne retourne rien, elle affiche.
    """
    # Étape 0 : Récupération de l'exemple et du vrai input, déjà parsés
    example = parse(read_input("example.txt"))

    # Le vrai input est personnel (il est dans le .gitignore) : il peut
    # être absent, par exemple sur un clone frais du dépôt. On le
    # charge seulement s'il existe, sinon on continue avec l'exemple.
    has_input = False
    data = []

    if (BASE_DIR / "input.txt").exists():
        data = parse(read_input("input.txt"))
        has_input = True
        print("Input : ", len(data), " lignes chargées")
    else:
        has_input = False
        print("Input : fichier input.txt absent, étapes 2 et 4 indisponibles")

    # --- Étape 1 (active) : l'exemple, partie 1 ---
    print(example)
    print("Example - Part 1:", part1(example))

    # --- Étape 2 : le vrai input, partie 1 ---
    # if has_input:
        # print("Part 1:", part1(data))

    # --- Étape 3 : l'exemple, partie 2 ---
    # print(example)
    # print("Example - Part 2:", part2(example))

    # --- Étape 4 : le vrai input, partie 2 ---
    # if has_input:
        # print("Part 2:", part2(data))


# Cette condition signifie : « roule main() seulement si on lance
# ce fichier directement ». Si un autre fichier importait solution.py,
# main() ne partirait pas tout seul.
if __name__ == "__main__":
    main()