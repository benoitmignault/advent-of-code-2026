"""Advent of Code 2026 - Jour 10.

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
import heapq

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
    """Découpe le texte brut en régions séparées par des lignes vides.

    Chaque région est une liste de lignes, chaque ligne une chaîne de caractères
    représentant une rangée de la grille. Les lignes vides du texte servent de
    séparateurs et ne sont pas conservées. La dernière région est ajoutée même si
    le fichier ne se termine pas par une ligne vide.

    **Paramètres**
    data (str): Le texte brut retourné par read_input().

    **Retour**
    list[list[str]]: Une liste de régions, chaque région étant une liste de lignes.

    **Exemple**
    parse("#@.#\\n#..S#\\n\\n#@S#") retourne [["#@.#", "#..S#"], ["#@S#"]], soit
    deux régions : la première de deux lignes, la deuxième d'une seule.
    """
    # Nous avons des grilles représentant des régions séparé par des lignes vides. 
    # On va créer une liste de doubles listes, chaque double liste représentant une région.
    regions = []
    current_region = []
    for line in data.splitlines():
        # Si on arrive sur une ligne vide, on ajoute la région actuelle à la liste des régions 
        # et on réinitialise la région actuelle.
        if line.strip() == "":
            if current_region:
                regions.append(current_region)
                current_region = []
        else:
            current_region.append(line)
    
    # Il est important d'ajouter la dernière région si le fichier ne se termine pas par une ligne vide.
    if current_region:
        regions.append(current_region)
        
    return regions


def get_robot_coordinates(regions: list[list[str]]) -> list[dict[tuple[int, int], int]]:
    """Repère les positions de départ des robots dans chaque région.

    On parcourt chaque région case par case et on note la position (row, col) de
    chaque "@" dans un dictionnaire propre à la région. La valeur associée démarre
    à 0 : c'est un placeholder que part1 remplacera par la plus courte distance du
    robot vers un abri, calculée par distance_minimale().

    **Paramètres**
    regions (list[list[str]]): Les régions à parcourir, chacune étant une liste de
    lignes de caractères.

    **Retour**
    list[dict[tuple[int, int], int]]: Un dictionnaire par région, dans le même ordre
    que regions, associant la position de départ de chaque robot à 0 en attendant
    le calcul de sa distance.

    **Exemple**
    Sur la première région de l'exemple, le dictionnaire retourné est
    {(1, 1): 0, (1, 7): 0, (1, 13): 0}, pour les trois robots de la région.
    """  
    # Une liste des regions pour acceuillir chaque dictionnaire de coordonnées des robots.
    robot_coordinates = []
    
    for region in regions: 
        # Création d'un dictionnaire vide en vue de trouver les coordonnées des robots dans la région.
        region_robot_coordinates = {}
        for row_index, row in enumerate(region):
            for col_index, position in enumerate(row):
                if position == "@":
                    # On ajoute les coordonnées du robot dans le dictionnaire avec la valeur 0.
                    # La valeur 0 correspond à la distance initiale du robot par rapport à l'abri.
                    region_robot_coordinates[(row_index, col_index)] = 0
        
        # Une fois les coordonnées des robots de la région trouvées, on ajoute le dictionnaire de la region dans la liste des régions.
        robot_coordinates.append(region_robot_coordinates)
        
    return robot_coordinates


# Les positions relatives pour se déplacer dans les quatre directions (haut, bas, gauche, droite).
DELTAS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def distance_minimale(region: list[str], 
                      position: tuple[int, int],
                      visitees: set[tuple[int, int]]) -> int | None:
    """Calcule la plus courte distance d'une position jusqu'à un abri.

    Exploration en profondeur (DFS) : on essaie un voisin à la fois, on ferme le
    sentier derrière soi en marquant les cases visitées pour ne jamais tourner en
    rond, et on rouvre chaque case en reculant pour laisser les autres candidats
    passer. La distance se reconstruit en remontant : l'abri retourne 0, chaque
    niveau ajoute son pas. Un cul-de-sac retourne None, que l'appelant ignore en
    passant au candidat suivant. On fait confiance à la bordure de "#" pour ne
    jamais sortir de la grille.

    **Paramètres**
    region (list[str]): La région à explorer, une liste de lignes de caractères.
    position (tuple[int, int]): La case courante, en (row, col).
    visitees (set[tuple[int, int]]): Les cases du chemin courant, fermées pendant
    l'exploration. Ensemble vide au premier appel.

    **Retour**
    int | None: Le nombre minimal d'instructions pour atteindre un abri depuis
    position, ou None si aucun abri n'est atteignable par ce chemin.

    **Exemple**
    distance_minimale(première_région, (1, 1), set()) retourne 8, la distance du
    premier robot de l'exemple jusqu'à son abri.
    """
    row, col = position

    # Cas de base : on est sur un abri, distance restante = 0
    if region[row][col] == "S":
        return 0

    visitees.add(position)
    meilleur = None

    # On boucle sur les 4 voisins (haut, bas, gauche, droite) pour explorer les chemins possibles.
    for dr, dc in DELTAS:
        # On récupère les coordonnées du voisin dans la direction actuelle.
        voisin = (row + dr, col + dc)
        
        # On est déjà passer par cette position, on ne peut pas repasser.
        if voisin in visitees:
            continue
        
        # On retrouve un mur, on ne peut pas passer par là.
        if region[voisin[0]][voisin[1]] == "#":
            continue

        resultat = distance_minimale(region, voisin, visitees)
        if resultat is not None:
            candidat = resultat + 1
            if meilleur is None or candidat < meilleur:
                meilleur = candidat
                
    # On dépille la position actuelle pour permettre d'autres chemins.
    visitees.remove(position)
    
    return meilleur


def part1(regions: list[list[str]]) -> int:
    """Calcule le produit des distances minimales totales de chaque région.

    Pour chaque région, on repère les robots, on calcule la plus courte distance
    de chacun vers un abri avec distance_minimale(), et on additionne ces distances
    pour obtenir le total de la région. La réponse est le produit des totaux de
    toutes les régions. Un robot qui ne peut atteindre aucun abri fait échouer le
    calcul avec une ValueError plutôt que de fausser la somme en silence.

    **Paramètres**
    regions (list[list[str]]): Les régions à traiter, chacune étant une liste de
    lignes de caractères.

    **Retour**
    int: Le produit, entre les régions, de la somme des distances minimales des
    robots de chaque région.

    **Exemple**
    Sur l'exemple de l'énoncé, les totaux des trois régions sont 28, 36 et 48,
    et part1 retourne 28 * 36 * 48 = 48384.
    """
    # On récupère les coordonnées des robots pour chaque région.
    robot_coordinates = get_robot_coordinates(regions)

    produit = 1
    # Récupère la région X qui vont avec la liste des robots de la région X.
    for region, robots in zip(regions, robot_coordinates):
        
        # On initialise la somme des distances pour la région actuelle.
        total_region = 0
        for position in robots:
            distance = distance_minimale(region, position, set())
            if distance is None:
                raise ValueError(f"Aucun abri atteignable depuis {position}")
            robots[position] = distance
            
            total_region += distance
          
        # On multiplie le total de la région au produit global.  
        produit *= total_region

    return produit


def part2(regions: list[list[str]]) -> int:
    """Calcule le produit des minima en mode diffusion de chaque région.

    Pour chaque région, minimum_broadcast() trouve le plus petit nombre
    d'instructions diffusées pour placer tous les robots dans des abris en même
    temps. La réponse est le produit de ces minima entre les régions.

    **Paramètres**
    regions (list[list[str]]): Les régions à traiter, chacune étant une liste de
    lignes de caractères.

    **Retour**
    int: Le produit, entre les régions, du nombre minimal d'instructions en mode
    diffusion de chaque région.

    **Exemple**
    Sur l'exemple de l'énoncé, les minima des trois régions sont 21, 16 et 34,
    et part2 retourne 21 * 16 * 34 = 11424.
    """
    produit = 1
    for region in regions:
        produit *= minimum_broadcast(region)
    return produit


def minimum_broadcast(region: list[str]) -> int:
    """Calcule le nombre minimal d'instructions en mode diffusion pour une région.

    Recherche A* sur les états du groupe : un état est l'ensemble des positions
    des robots à un instant donné, et une instruction transforme un état en un
    nouvel état. Chaque état est exploré dans l'ordre de son score estimé,
    instructions déjà faites plus estimation du restant, l'estimation étant la
    plus grande distance d'un robot à son abri. Comme l'estimation ne surestime
    jamais, le premier état gagnant trouvé donne le minimum garanti.

    **Paramètres**
    region (list[str]): La région, une liste de lignes de caractères.

    **Retour**
    int: Le nombre minimal d'instructions pour que tous les robots soient dans
    un abri en même temps.

    **Exemple**
    Sur les trois régions de l'exemple, retourne 21, 16 et 34.
    """
    depart = tuple(sorted((row_index, col_index)
        for row_index, row in enumerate(region)
        for col_index, position in enumerate(row)
        if position == "@"
    ))
    
    abris = {
        (row_index, col_index)
        for row_index, row in enumerate(region)
        for col_index, position in enumerate(row)
        if position == "S"
    }
    
    distances = distances_abri(region)
    if any(position not in distances for position in depart):
        raise ValueError("Aucun abri atteignable depuis un robot")

    # Tas de priorité : (score total estimé, instructions faites, état)
    tas = [(estimation(depart, distances), 0, depart)]
    meilleur_g = {depart: 0}

    while tas:
        # score n'est pas utilisé, mais il est nécessaire pour que le tas fonctionne correctement.
        _score, instructions, etat = heapq.heappop(tas)
        if instructions > meilleur_g.get(etat, float("inf")):
            continue
        if set(etat).issubset(abris):
            return instructions

        for dr, dc in DELTAS:
            nouvel_etat = appliquer_instruction(region, etat, dr, dc)
            nouvelles_instructions = instructions + 1
            if nouvelles_instructions < meilleur_g.get(nouvel_etat, float("inf")):
                meilleur_g[nouvel_etat] = nouvelles_instructions
                heapq.heappush(
                    tas,
                    (nouvelles_instructions + estimation(nouvel_etat, distances),
                     nouvelles_instructions, nouvel_etat),
                )

    raise ValueError("Aucune séquence ne place tous les robots dans des abris")


def distances_abri(region: list[str]) -> dict[tuple[int, int], int]:
    """Calcule la distance de chaque case à l'abri le plus proche.

    Parcours en largeur (BFS) qui part de tous les abris en même temps : les
    abris sont à distance 0, leurs voisins libres à distance 1, et ainsi de
    suite, niveau par niveau. La première fois qu'on atteint une case, c'est
    par le chemin le plus court. Cette carte sert à l'estimation de l'A* dans
    minimum_broadcast().

    **Paramètres**
    region (list[str]): La région, une liste de lignes de caractères.

    **Retour**
    dict[tuple[int, int], int]: La distance minimale de chaque case libre à
    l'abri le plus proche. Les cristaux "#" ne sont pas dans le dictionnaire.

    **Exemple**
    Sur la première région de l'exemple, l'abri en (5, 5) est à distance 0 et
    le premier robot, en (1, 1), est à distance 8 de son abri.
    """
    # BFS depuis les abris : distance de chaque case à l'abri le plus proche
    distances = {}
    niveau = []
    for row_index, row in enumerate(region):
        for col_index, position in enumerate(row):
            if position == "S":
                distances[(row_index, col_index)] = 0
                niveau.append((row_index, col_index))

    distance = 0
    while niveau:
        niveau_suivant = []
        for row, col in niveau:
            for dr, dc in DELTAS:
                voisin = (row + dr, col + dc)
                if voisin not in distances and region[voisin[0]][voisin[1]] != "#":
                    distances[voisin] = distance + 1
                    niveau_suivant.append(voisin)
        niveau = niveau_suivant
        distance += 1

    return distances


def estimation(etat: tuple[tuple[int, int], ...],
               distances: dict[tuple[int, int], int]) -> int:
    """Estime le nombre minimal d'instructions restantes pour un état.

    C'est la plus grande distance d'un robot à son abri : même dans le meilleur
    des cas, il faudra au moins ce nombre d'instructions. Cette estimation ne
    surestime jamais le vrai restant, ce qui garantit que l'A* trouve le minimum.

    **Paramètres**
    etat (tuple[tuple[int, int], ...]): Les positions actuelles des robots.
    distances (dict[tuple[int, int], int]): La distance de chaque case à l'abri
    le plus proche, calculée par distances_abri().

    **Retour**
    int: Le nombre minimal d'instructions encore nécessaires, en estimation.
    """
    return max(distances[position] for position in etat)


def appliquer_instruction(region: list[str], etat: tuple[tuple[int, int], ...],
                          dr: int, dc: int) -> tuple[tuple[int, int], ...]:
    """Applique une instruction en mode diffusion à tout le groupe de robots.

    Chaque robot essaie de se déplacer dans la direction (dr, dc) : il avance si
    la case visée n'est pas un cristal "#", sinon il reste sur place. Le nouvel
    état est trié pour que le même groupe de positions donne toujours le même
    état, peu importe l'ordre des robots.

    **Paramètres**
    region (list[str]): La région, une liste de lignes de caractères.
    etat (tuple[tuple[int, int], ...]): Les positions actuelles des robots, en
    (row, col).
    dr (int): Le déplacement vertical de l'instruction (-1, 0 ou 1).
    dc (int): Le déplacement horizontal de l'instruction (-1, 0 ou 1).

    **Retour**
    tuple[tuple[int, int], ...]: Le nouvel état du groupe après l'instruction,
    positions triées.

    **Exemple**
    Sur la première région de l'exemple, appliquer "droite" (0, 1) à l'état
    initial ((1, 1), (1, 7), (1, 13)) retourne ((1, 1), (1, 8), (1, 14)) : le
    premier robot est bloqué par un cristal et reste sur place, les deux autres
    avancent.
    """
    nouvelles_positions = []
    for row, col in etat:
        # La position visée par le robot après l'instruction.
        voisin = (row + dr, col + dc)
        if region[voisin[0]][voisin[1]] != "#":
            nouvelles_positions.append(voisin)
        else:
            nouvelles_positions.append((row, col))
            
    return tuple(sorted(nouvelles_positions))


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
    if has_input:
        print("Part 1:", part1(data))

    # --- Étape 3 : l'exemple, partie 2 ---
    print(example)
    print("Example - Part 2:", part2(example))

    # --- Étape 4 : le vrai input, partie 2 ---
    if has_input:
        print("Part 2:", part2(data))


# Cette condition signifie : « roule main() seulement si on lance
# ce fichier directement ». Si un autre fichier importait solution.py,
# main() ne partirait pas tout seul.
if __name__ == "__main__":
    main()