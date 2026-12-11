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


def parse(data: str) -> list[list[str]]:
    """Transforme le texte brut en grille de caractères, ligne par ligne.

    Chaque ligne du texte devient une rangée de la grille, et chaque
    caractère de la ligne devient une cellule : grid[row][col] donne le
    caractère à la rangée row et à la colonne col, indices à partir de 0.

    **Paramètres**
    data (str): Le texte brut retourné par read_input().

    **Retour**
    list[list[str]]: La grille, une liste de rangées de caractères.

    **Exemple**
    >>> parse("F-7\n|#|")
    [['F', '-', '7'], ['|', '#', '|']]
    """
    grid = []

    for line in data.splitlines():
        row = []
        for char in line:
            row.append(char)

        grid.append(row)

    return grid


# Les deux directions de connexion de chaque forme de piste connue.
# Sert à vérifier la réciprocité avec les voisins et à filtrer les formes
# candidates. "." (inconnu) et "#" (obstruction) sont absents volontairement :
# ce ne sont pas des formes.
CONNECTIONS = {
    "|": {"N", "S"},
    "-": {"W", "E"},
    "F": {"S", "E"},
    "7": {"S", "W"},
    "L": {"N", "E"},
    "J": {"N", "W"},
}

# Temps d'impression de base de chaque forme, en microsecondes (énoncé).
# Utilisé seulement au moment du calcul du total, multiplié par le facteur
# de position de la tuile.
PRINTING_COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

# La direction opposée de chaque direction. Quand on regarde un voisin dans
# la direction D, il doit posséder RECIPROCAL[D] pour se connecter vers nous.
RECIPROCAL = {"N": "S", "S": "N", "W": "E", "E": "W"}


def part1(grid: list[list[str]]) -> int:
    """Résout la partie 1 : déduit les pistes endommagées, puis calcule le temps d'impression.

    La déduction se fait par passes répétées sur une copie de travail de la
    grille (l'originale n'est pas modifiée). À chaque passe, chaque cellule "."
    est examinée : ses quatre voisins classent chaque direction comme forcée
    (un voisin connu se connecte vers elle, la réciprocité oblige) ou interdite
    (un mur, ou un voisin connu qui ne se connecte pas vers elle). Une forme
    candidate survit si elle contient toutes les directions forcées et aucune
    des interdites ; s'il n'en survit qu'une, elle est écrite dans la grille.
    Les passes se répètent tant qu'au moins une forme a été déduite, car une
    nouvelle forme peut débloquer ses voisins. Les "." restants à la fin sont
    ceux qu'on ne peut pas déduire. Le total est ensuite calculé par
    calcul_temps_execution() sur la grille complétée.

    **Paramètres**
    grid (list[list[str]]): La grille de départ, parsée par parse().

    **Retour**
    int: Le temps d'impression total des pistes connues et déduites,
    en microsecondes.

    **Exemple**
    >>> part1([list("...#.."), list("......"), list("F...F."),
    ...        list("L..7.."), list("......"), list("...#..")])
    290521
    """
    # On initialise une variable pour suivre si des changements ont été faits
    changed = True
    working_grid = [row.copy() for row in grid]
    
    while changed:
        # Le but est aller remettre à True si on a une modification dans la grille
        changed = False
        
        for row_index, row in enumerate(working_grid):
            for col_index, cell in enumerate(row):
                                
                if cell == ".":
                    # On va regarder les voisins pour déterminer les formes possibles
                    # Étape 1 : récupérer les voisins, en utilisant get_cell() pour gérer les bords
                    voisins = {
                        "N": get_cell(working_grid, row_index - 1, col_index),
                        "S": get_cell(working_grid, row_index + 1, col_index),
                        "W": get_cell(working_grid, row_index, col_index - 1),
                        "E": get_cell(working_grid, row_index, col_index + 1)
                    }
                    
                    forced = set()
                    forbidden = set()

                    # Étape 2 : analyser les voisins pour déterminer les directions forcées et interdites
                    for direction, voisin in voisins.items():
                        if voisin == "#":
                            # Un mur : aucune connexion possible dans cette direction
                            forbidden.add(direction)
                        elif voisin in CONNECTIONS:
                            # Une forme connue : est-ce qu'elle se connecte vers nous ?
                            if RECIPROCAL[direction] in CONNECTIONS[voisin]:
                                forced.add(direction)
                            else:
                                forbidden.add(direction)                                
                        else:
                            # Sinon, voisin == "." : on ne sait pas encore, on ne touche à rien
                            pass
                        
                    # Étape 3 : filtrer les formes candidates
                    candidates = []
                    for shape, directions in CONNECTIONS.items():
                        # On garde la forme candidate si elle contient toutes les directions forcées
                        if forced.issubset(directions) and directions.isdisjoint(forbidden):
                            candidates.append(shape)

                    if len(candidates) == 1:
                        working_grid[row_index][col_index] = candidates[0]
                        changed = True
    
    return calcul_temps_execution(working_grid)


def get_cell(grid: list[list[str]], row: int, col: int) -> str:
    """Retourne la cellule à (row, col), ou "#" si elle est hors de la grille.

    Le dehors de la grille se comporte exactement comme une obstruction :
    aucune piste ne peut s'y connecter. En retournant "#" pour les positions
    hors limites, cette fonction permet au code de déduction de demander les
    voisins d'une cellule sans vérifier les bornes à chaque fois — un seul
    endroit s'en occupe, ici.

    **Paramètres**
    grid (list[list[str]]): La grille dans laquelle chercher.
    row (int): L'indice de la rangée, à partir de 0 ; peut être hors limites.
    col (int): L'indice de la colonne, à partir de 0 ; peut être hors limites.

    **Retour**
    str: Le caractère à cette position, ou "#" si la position est dehors.

    **Exemple**
    >>> grid = [["F", "-", "7"], ["|", "#", "|"], ["L", "-", "J"]]
    >>> get_cell(grid, 0, 0)
    'F'
    >>> get_cell(grid, -1, 0)
    '#'
    """
    if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
        return "#"
    return grid[row][col]


# Donction pour calculer le cout d'une grille donnée, 
# en fonction des types de cases et de leurs coûts d'impression.
def calcul_temps_execution(grid: list[list[str]]) -> int:
    """Calcule le temps d'impression total des pistes connues d'une grille.

    Chaque forme connue ou déduite coûte son temps de base dans PRINTING_COSTS,
    multiplié par son facteur de position : 1 + row_index + 1000 * col_index.
    Les indices commencent à 0 : descendre d'une rangée ajoute 1 au facteur,
    avancer d'une colonne ajoute 1000. Les obstructions "#" et les pistes
    endommagées "." non résolues sont ignorées, car elles ne sont pas des clés
    de PRINTING_COSTS.

    **Paramètres**
    grid (list[list[str]]): La grille à évaluer, parsée par parse() et
    éventuellement complétée par la déduction.

    **Retour**
    int: Le temps d'impression total, en microsecondes.

    **Exemple**
    >>> calcul_temps_execution([["F", "-", "7"], ["|", "#", "|"], ["L", "-", "J"]])
    50104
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
    test_grid = [
        ["F", "-", "7"], 
        ["|", "#", "|"], 
        ["L", "-", "J"],]
    
    print("Temps d'impression pour la grille de test :", calcul_temps_execution(test_grid))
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
    if has_input:
        print("Part 1:", part1(data))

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