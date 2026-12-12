"""Advent of Code 2026 - Jour 09.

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

# La direction opposée de chaque direction. Quand on regarde un voisin dans
# la direction D, il doit posséder RECIPROCAL[D] pour se connecter vers nous.
RECIPROCAL = {"N": "S", "S": "N", "W": "E", "E": "W"}

# Déplacement (ligne, colonne) pour avancer d'une case dans chaque direction :
# N monte d'une ligne, S descend, W recule d'une colonne, E avance.
DELTAS = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}

def part1(grid: list[list[str]]) -> int:
    return calcul_temps_execution(deduire(grid))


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


# Fonction pour calculer le coût d'une grille donnée,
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
    # On parcourt chaque cellule de la grille et on ajoute le coût d'impression
    # enumerate() fournit à la fois l'indice de la ligne et son contenu
    for row_index, row in enumerate(grid):
        # Même chose pour obtenir l'indice de chaque colonne
        for col_index, cell in enumerate(row):
            # Les "#" et les "." non résolus sont ignorés automatiquement
            if cell in PRINTING_COSTS:                
                position_factor = 1 + row_index + 1000 * col_index
                total_cost += PRINTING_COSTS[cell] * position_factor

    return total_cost


def part2(grid: list[list[str]]) -> int:
    """Répare toutes les pistes endommagées et retourne le temps d'impression total.

    Contrairement à la Partie 1, chaque "." doit recevoir une forme, et toutes les
    pistes doivent former une seule boucle fermée géante. La réparation elle-même est
    faite par resoudre(), qui essaie les candidates des cellules bloquées et recule
    quand une hypothèse casse. Il ne reste ici qu'à scorer la grille réparée.

    **Paramètres**
    grid (list[list[str]]): La grille de caractères à réparer, avec des "." à déduire.

    **Retour**
    int: Le temps d'impression total de la grille réparée, en microsecondes, calculé
    par calcul_temps_execution().

    **Exemple**
    Sur l'exemple de la Partie 2, part2() retourne 662985.
    """
    solution = resoudre(grid)
    
    if solution is None:
        raise ValueError("Aucune solution trouvée pour la Partie 2")
    
    return calcul_temps_execution(solution)


def candidats(grid: list[list[str]], row: int, col: int) -> list[str]:
    """Liste les formes possibles pour une cellule, selon ses quatre voisins.

    Chaque voisin donne un verdict sur sa direction : un "#" ou une forme connue qui
    ne pointe pas vers nous interdit la direction, une forme connue qui pointe vers
    nous la force, et un "." ne dit rien. Une forme est candidate si elle contient
    toutes les directions forcées (forced.issubset) et aucune direction interdite
    (directions.isdisjoint(forbidden)).

    **Paramètres**
    grid (list[list[str]]): La grille de caractères à consulter.
    row (int): L'indice de ligne de la cellule, 0 pour la première ligne.
    col (int): L'indice de colonne de la cellule, 0 pour la première colonne.

    **Retour**
    list[str]: Les formes compatibles avec les voisins, dans l'ordre de CONNECTIONS.
    Une seule forme signifie qu'elle est forcée, zéro signifie une contradiction,
    et deux ou plus signifie qu'il faudra essayer une hypothèse pour trancher.

    **Exemple**
    Dans l'exemple après deduire(), la cellule (1, 1) a forced = {"W"} et
    forbidden = {"N"} : candidats() retourne ["-", "7"].
    """
    # Étape 1 : récupérer les voisins, en utilisant get_cell() pour gérer les bords
    voisins = {
        "N": get_cell(grid, row - 1, col),
        "S": get_cell(grid, row + 1, col),
        "W": get_cell(grid, row, col - 1),
        "E": get_cell(grid, row, col + 1)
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

    return candidates


def deduire(grid: list[list[str]]) -> list[list[str]]:
    """Déduit toutes les formes forcées par les voisins, passe après passe.

    Pour chaque ".", on calcule ses candidates avec candidats() : si une seule forme
    survit au filtrage, elle est placée immédiatement et devient un voisin connu pour
    les cellules suivantes. On répète les passes tant qu'au moins une forme a été
    placée, parce qu'une déduction peut en forcer d'autres. Les cellules à deux
    candidates ou plus restent des "." : les trancher demande une hypothèse, ce qui
    est le travail de resoudre(), pas de cette fonction. La grille reçue n'est jamais
    modifiée, on travaille sur une copie.

    **Paramètres**
    grid (list[list[str]]): La grille de caractères à traiter, avec des "." à déduire.

    **Retour**
    list[list[str]]: Une copie de la grille où toutes les formes forcées ont été
    placées. Peut encore contenir des "." si les règles locales ne suffisent pas.

    **Exemple**
    Sur l'exemple de la Partie 1, deduire() transforme la grille brute en
    F-7#F7 / L..... / F..JF. / L..7.. / F..... / L-J#LJ, avec des "." restants
    que seule la Partie 2 peut trancher.
    """
    changed = True
    working_grid = [row.copy() for row in grid]
    
    while changed:
        # Le but est d'aller remettre à True si on a une modification dans la grille
        changed = False
        
        for row_index, row in enumerate(working_grid):
            for col_index, cell in enumerate(row):
                                
                if cell == ".":
                    # On va regarder les voisins pour déterminer les formes possibles
                    # Étape 1 : récupérer les voisins, en utilisant get_cell() pour gérer les bords                    

                    # On va regarder les voisins pour déterminer les formes possibles
                    candidates = candidats(working_grid, row_index, col_index)

                    if len(candidates) == 1:
                        working_grid[row_index][col_index] = candidates[0]
                        changed = True
                            
    return working_grid


def boucle_unique(grid: list[list[str]]) -> bool:
    """Vérifie qu'une grille complète forme une seule boucle fermée géante.

    On marche le circuit depuis la première case non-"#" : chaque forme a exactement
    deux bras, on entre par l'un et on ressort par l'autre, jusqu'à revenir au départ.
    Si le nombre de cases visitées égale le nombre total de cases non-"#", toutes les
    pistes appartiennent au même circuit. Sinon, il existe au moins une boucle séparée,
    même si chaque case est connectée à exactement deux voisines.

    **Paramètres**
    grid (list[list[str]]): La grille complète à vérifier, sans aucun "." restant.

    **Retour**
    bool: True si la marche depuis le départ visite toutes les cases non-"#" avant de
    revenir au point de départ. False s'il y a plusieurs boucles, ou aucune case
    non-"#" dans la grille.

    **Exemple**
    Sur la grille réparée de l'exemple, la marche visite les 34 cases non-"#" avant de
    revenir au départ : retourne True. Sur la fausse solution à trois boucles
    (6 + 22 + 6 cases), la marche revient au départ après 6 cases : retourne False.
    """
    total = 0
    depart = None
    for row_index, row in enumerate(grid):
        for col_index, cell in enumerate(row):
            if cell != "#":
                total += 1
                if depart is None:
                    depart = (row_index, col_index)

    if depart is None:
        return False

    precedent = None
    courant = depart
    visites = 0
    while True:
        visites += 1
        row_index, col_index = courant
        voisins = []
        for direction in CONNECTIONS[grid[row_index][col_index]]:
            dr, dc = DELTAS[direction]
            voisins.append((row_index + dr, col_index + dc))

        suivant = voisins[0] if voisins[1] == precedent else voisins[1]
        if suivant == depart:
            break
        precedent = courant
        courant = suivant

    return visites == total


def boucle_prematuree(grid: list[list[str]]) -> bool:
    """Détecte si une boucle fermée trop petite existe déjà dans la grille partielle.

    On marche chaque chemin de cases connues en suivant les bras des formes : on entre
    par un bras, on ressort par l'autre. Si la marche revient à son point de départ
    sans rencontrer de ".", c'est une boucle fermée. Si elle ne couvre pas toutes les
    cases non-"#", elle est prématurée : la condition d'une seule boucle géante est
    déjà violée, peu importe comment les "." restants seront remplis.

    **Paramètres**
    grid (list[list[str]]): La grille partielle à vérifier, pouvant contenir des ".".

    **Retour**
    bool: True si une boucle fermée ne couvrant pas toutes les cases non-"#" existe,
    ce qui rend la grille impossible à compléter validement. False sinon.

    **Exemple**
    Sur la grille après avoir supposé "-" en (1, 1) dans l'exemple, la marche depuis
    le F en (0, 0) revient au départ après 6 cases, alors que la grille compte 33
    cases non-"#" : retourne True.
    """
    total = 0
    for row in grid:
        for cell in row:
            if cell != "#":
                total += 1

    visitees = set()
    for row_index, row in enumerate(grid):
        for col_index, cell in enumerate(row):
            if cell in CONNECTIONS and (row_index, col_index) not in visitees:
                depart = (row_index, col_index)
                precedent = None
                courant = depart
                compte = 0
                
                while True:
                    visitees.add(courant)
                    compte += 1
                    r, c = courant
                    voisins = []
                    for direction in CONNECTIONS[grid[r][c]]:
                        dr, dc = DELTAS[direction]
                        voisins.append((r + dr, c + dc))

                    suivant = voisins[0] if voisins[1] == precedent else voisins[1]
                    if get_cell(grid, suivant[0], suivant[1]) not in CONNECTIONS:
                        break
                    if suivant == depart:
                        if compte < total:
                            return True
                        break
                    if suivant in visitees:
                        break
                    precedent = courant
                    courant = suivant

    return False


def resoudre(grid: list[list[str]]) -> list[list[str]] | None:
    """Complète la grille pour que toutes les pistes forment une seule boucle fermée géante.

    Principe : déduire tout ce qui est forcé avec deduire(), puis choisir la cellule
    bloquée avec le moins de candidates et essayer chacune sur une copie de la grille,
    en recommençant récursivement. Une hypothèse est abandonnée dès qu'une boucle se
    referme trop tôt (boucle_prematuree) ou qu'une cellule tombe à zéro candidate.
    La grille reçue n'est jamais modifiée.

    **Paramètres**
    grid (list[list[str]]): La grille de caractères à compléter, avec des "." à déduire.

    **Retour**
    list[list[str]] | None: La grille complétée, sans aucun ".", formant une seule
    boucle qui visite toutes les cases non-"#". None si aucune candidate ne mène à
    une solution valide, ce qui signale à l'appelant que son hypothèse est morte.

    **Exemple**
    resoudre(parse("...#..\\n......\\nF...F.\\nL..7..\\n......\\n...#..")) retourne la
    grille réparée F-7#F7 / L7|FJ| / FJLJFJ / L7F7L7 / FJ|L7| / L-J#LJ.
    """
    grid = deduire(grid)
    
    if boucle_prematuree(grid):
        return None

    # Étape 1 : choisir la cellule bloquée avec le moins de candidates
    cible = None
    candidats_cible = None
    for row_index, row in enumerate(grid):
        for col_index, cell in enumerate(row):
            if cell == ".":
                candidates = candidats(grid, row_index, col_index)
                if len(candidates) == 0:
                    return None
                if candidats_cible is None or len(candidates) < len(candidats_cible):
                    cible = (row_index, col_index)
                    candidats_cible = candidates

    if cible is None or candidats_cible is None:
        return grid if boucle_unique(grid) else None

    # Étape 2 : essayer chaque candidate, sur une copie, et propager
    row_index, col_index = cible
    for shape in candidats_cible:
        copie = [row.copy() for row in grid]
        copie[row_index][col_index] = shape
        resultat = resoudre(copie)
        if resultat is not None:
            return resultat

    # Aucune candidate n'a mené à une solution : cette hypothèse est morte
    return None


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
    
    # Étape 0 part2 : Récupération de l'exemple de la partie 2, déjà parsé
    example_part2 = parse(read_input("example-part2.txt"))
    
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
    print(example_part2)
    print("Example - Part 2:", part2(example_part2))

    # --- Étape 4 : le vrai input, partie 2 ---
    if has_input:
        print("Part 2:", part2(data))


# Cette condition signifie : « roule main() seulement si on lance
# ce fichier directement ». Si un autre fichier importait solution.py,
# main() ne partirait pas tout seul.
if __name__ == "__main__":
    main()