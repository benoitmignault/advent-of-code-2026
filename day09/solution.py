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


def parse(data: str) -> list[str]:
    """Transforme le texte brut en une structure facile à parcourir.

    C'est ICI qu'on adapte le découpage selon le puzzle du jour :
    par lignes (défaut), par nombres, par blocs séparés par une
    ligne vide, en grille de caractères, etc.

    Paramètres :
        data (str) : Le texte brut retourné par read_input().

    Retour :
        list[str] : Une liste contenant une entrée par ligne du texte.

    Exemple :
        >>> parse("ligne 1\nligne 2")
        ['ligne 1', 'ligne 2']
    """
    # Une grille à 2D row/col peut être construite ainsi :
    grid = []
    
    for line in data.splitlines():
        row = []
        for char in line:
                    row.append(char)

        grid.append(row)

    return grid


# Dictionnaire des connexions possibles pour chaque type de case.
CONNECTIONS = {
    "|": {"N", "S"},
    "-": {"W", "E"},
    "F": {"S", "E"},
    "7": {"S", "W"},
    "L": {"N", "E"},
    "J": {"N", "W"},
}

PRINTING_COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def part1(grid: list[list[str]]) -> int:
    """Résout la partie 1 du puzzle.

    Paramètres :
        grid (list[list[str]]) : La grille de données déjà parsée par parse().

    Retour :
        int : La réponse de la partie 1.
              (Changer le type de retour si le puzzle demande
              autre chose, ex. : une chaîne de caractères.)

    À faire :
        Remplacer le ``return 0`` par le vrai calcul du jour.
    """
    # TODO
    return 0


# Donction pour calculer le cout d'une grille donnée, 
# en fonction des types de cases et de leurs coûts d'impression.
def calcul_temps_execution(grid: list[list[str]]) -> int:
    """Calcule le temps d'impression total pour une grille donnée.

    Paramètres :
        grid (list[list[str]]) : La grille de données déjà parsée par parse().

    Retour :
        int : Le temps d'impression total pour la grille.
    """
    total_cost = 0
    # On parcours chaque cellule de la grille et on ajoute le coût d'impression
    # enumerate() fournit à la fois l'indice de la ligne et son contenu
    for row_index, row in enumerate(grid):
        # Même chose pour obtenir l'indice de chaque colonne
        for col_index, cell in enumerate(row):
            # Les "#" et les "." non résolus sont ignorés automatiquement
            if cell in PRINTING_COSTS:                
                position_factor = 1 + row_index + 1000 * col_index
                total_cost += PRINTING_COSTS[cell] * position_factor

    return total_cost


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