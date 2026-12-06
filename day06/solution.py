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


def part1(connections: dict[int, set[int]]) -> int:
    """Trouve l'ID de la lumière exactement au milieu de la grille.

    Le côté de la grille est la racine carrée du nombre de lumières.
    On repère d'abord les coins (les lumières à exactement 2
    voisines), puis on explore la grille niveau par niveau depuis
    deux coins voisins de bord : chaque exploration donne, dans un
    dictionnaire, la distance de chaque lumière depuis ce coin. La
    lumière du centre est la seule dont les deux distances valent
    côté − 1, soit (côté // 2) + (côté // 2) : la moitié du trajet
    dans chaque dimension.

    Paramètres :
        connections (dict[int, set[int]]) : Les connexions parsées
            par parse(). Clé : l'ID d'une lumière ; valeur :
            l'ensemble des IDs de ses voisines.

    Retour :
        int : L'ID de la lumière au centre de la grille.

    Exemple :
        >>> connections = {7: {8, 5}, 8: {3, 6, 7}, 6: {8, 9, 5, 1},
        ...                9: {2, 4, 6}, 1: {3, 4, 6}, 4: {1, 9},
        ...                5: {2, 6, 7}, 2: {9, 5}, 3: {8, 1}}
        >>> part1(connections)
        6
    """
    # On commence par récupérer la taille de la grille, qui est un carré parfait. 
    # On peut donc en déduire la racine carrée pour connaître le côté du carré.
    side = isqrt(len(connections))   # len() d'un dictionnaire = son nombre de clés
    
    # Trouvons le milieu de la grille (X, Y), qui est le nœud central. Pour un carré de côté impair, c'est le nœud au centre.
    center = side // 2  # Le milieu de la grille est à l'index (side // 2, side // 2) si on numérote les nœuds de 0 à side-1 dans chaque dimension.
    
    # Pour calculer la distance d'un coin au centre, on doit faire l'addition des deux distances de X et Y, que nous avons avec center
    distance_corner_to_center = center + center
        
    # On récupère les connexions du nœud central 
    corners = []
    for node, neighbors in connections.items():
        if len(neighbors) == 2:     
            corners.append(node)
     
    # On choisit le premier coin au hasard pour commencer l'exploration
    corner_a = corners[0]    
    distances_a = explore(connections, corner_a)
    
    # Mais le 2e coin doit être égal de distance au centre, donc on choisit le coin qui est voisin du premier coin       
    corner_b = -1
    # On comparer chacun des coins avec sa distance par rapport au premier coin pour trouver le coin qui est à la distance du centre
    for corner in corners:
        if distances_a[corner] == side - 1:
            corner_b = corner
            break
 
    distances_b = explore(connections, corner_b)
    
    # Trouver le noeud commun des deux distionnaires de distances qui est à la distance du centre
    for node, dist_a in distances_a.items():        
        # Si la distance du noeud du coin A est égale à la distance du centre et que 
        # la distance du noeud du coin B est aussi égale à la distance du centre, alors c'est le nœud central
        if dist_a == distance_corner_to_center and distances_b[node] == distance_corner_to_center:
            return node
        
    return -1  # Ne devrait jamais arriver avec une grille valide


def explore(connections: dict[int, set[int]], start: int) -> dict[int, int]:
    """Explore la grille niveau par niveau depuis une lumière de départ.

    Parcours en largeur : on avance par niveaux successifs (les
    voisines du niveau courant forment le niveau suivant), en
    n'inscrivant chaque lumière qu'à sa première visite — ce qui
    garantit que son niveau de première visite est sa plus courte
    distance depuis le départ. L'exploration s'arrête quand un
    niveau ne découvre plus aucune nouvelle lumière.

    Paramètres :
        connections (dict[int, set[int]]) : Les connexions parsées
            par parse(). Clé : l'ID d'une lumière ; valeur :
            l'ensemble des IDs de ses voisines.
        start (int) : L'ID de la lumière de départ (distance 0).

    Retour :
        dict[int, int] : Les distances depuis le départ.
            Clé : l'ID d'une lumière ; valeur : sa distance
            (en nombre de fils) depuis start.

    Exemple :
        >>> connections = {7: {8, 5}, 8: {3, 6, 7}, 6: {8, 9, 5, 1},
        ...                9: {2, 4, 6}, 1: {3, 4, 6}, 4: {1, 9},
        ...                5: {2, 6, 7}, 2: {9, 5}, 3: {8, 1}}
        >>> explore(connections, 7)
        {7: 0, 8: 1, 5: 1, 3: 2, 6: 2, 2: 2, 9: 3, 1: 3, 4: 4}
    """
    distances = {start: 0} # dictionnaire : il y a un « : » → clé start, valeur 0
    current = {start}      # ensemble : aucun « : » → juste l'élément start
    level = 0

    while current:
        # On commence par le niveau 1 car le niveau 0 est le départ en dehord du while loop
        level += 1
        # On prépare un ensemble pour les nœuds du niveau suivant sans doublons
        next_level = set()

        # Chaque noeud, on doit vérifier ses voisins et les ajouter à l'ensemble du niveau suivant 
        # si on ne les a pas encore visités
        for node in current:
            # On chercher les voisins du nœud actuel dans le dictionnaire des connexions
            for neighbor in connections[node]:
                if neighbor not in distances:
                    # On assigne la distance à un noeud par rapport à un coin 
                    distances[neighbor] = level                    
                    next_level.add(neighbor)

        # Les noeuds à vérifier pour le niveau suivant, s'il y a lieu
        current = next_level

    return distances


def part2(connections: dict[int, set[int]], target_1: tuple[int, int] = (47, 30),
          target_2: tuple[int, int] = (29, 59), target_3: tuple[int, int] = (56, 35),
          light_id: int = 2026) -> str:
    """Trouve les coordonnées de la lumière cherchée, grille orientée.

    On reconstruit d'abord les positions relatives avec
    build_positions, puis on essaie les 8 sens possibles de la
    grille : pour chaque sens, on aligne la lumière 1 sur sa cible
    (TARGET_1) et on vérifie que les lumières 2 et 3 tombent sur
    leurs cibles (TARGET_2 et TARGET_3). Le seul sens qui passe les
    trois ancres est le bon ; on y lit les coordonnées de la
    lumière cherchée (LIGHT_ID), au format "x,y".

    Les ancres et la lumière cherchée sont des paramètres optionnels
    dont les valeurs par défaut sont celles du vrai puzzle : l'appel
    part2(data) les utilise telles quelles, et l'étape 3 de main()
    passe les valeurs de l'exemple pour valider le "12,22" attendu.

    Paramètres :
        connections (dict[int, set[int]]) : Les connexions parsées
            par parse(). Clé : l'ID d'une lumière ; valeur :
            l'ensemble des IDs de ses voisines.
        target_1 (tuple[int, int]) : La place imposée à la lumière 1.
        target_2 (tuple[int, int]) : La place imposée à la lumière 2.
        target_3 (tuple[int, int]) : La place imposée à la lumière 3.
        light_id (int) : L'ID de la lumière cherchée.

    Retour :
        str : Les coordonnées de la lumière cherchée, au format
            "x,y", prêtes à soumettre.

    Exemple :
        Sur l'exemple, avec les ancres (11, 20), (10, 22), (12, 20)
        et la lumière 7 cherchée, retourne "12,22".
    """
    TARGET_1 = target_1   # place imposée à la lumière 1
    TARGET_2 = target_2   # place imposée à la lumière 2
    TARGET_3 = target_3   # place imposée à la lumière 3
    LIGHT_ID = light_id   # la lumière cherchée
    
    size = isqrt(len(connections))
    size_minus_1 = size - 1  
    
    positions = build_positions(connections)
    print("Lumière 1 :", positions[1])
    print("Lumière 2 :", positions[2])
    print("Lumière 3 :", positions[3])
    
    # On passe à travers les 8 orientations possibles pour trouver celle qui respecte les positions imposées
    for sense in range(8):
        
        # On récupère les positions de bases des trois lumières de tests
        r1, c1 = positions[1]
        r2, c2 = positions[2]
        r3, c3 = positions[3]
        
        p1 = orient(r1, c1, sense, size_minus_1)
        p2 = orient(r2, c2, sense, size_minus_1)
        p3 = orient(r3, c3, sense, size_minus_1)
        
        # La distance entre la lumière de ma grille et la grille imposée par le système
        dx = TARGET_1[0] - p1[0]
        dy = TARGET_1[1] - p1[1]
               
        # On vérifie si les trois lumières sont aussi à la bonne position avec le même décalage 
        if (p1[0] + dx, p1[1] + dy) == TARGET_1 and (p2[0] + dx, p2[1] + dy) == TARGET_2 and (p3[0] + dx, p3[1] + dy) == TARGET_3:
            r, c = positions[LIGHT_ID]
            px, py = orient(r, c, sense, size_minus_1)
            
            return f"{px + dx},{py + dy}"
    
    return "Impossible de trouver une orientation qui respecte les positions imposées"


def build_positions(connections: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    """Reconstruit la position relative de chaque lumière dans la grille.
    
    On repère les coins (les lumières à exactement 2 voisines), puis
    on explore la grille niveau par niveau depuis deux coins voisins
    de bord : chaque exploration donne la distance de chaque lumière
    depuis ce coin. Les deux distances se combinent pour donner la
    rangée et la colonne de chaque lumière dans un repère local,
    dont le sens est arbitraire (il sera fixé par les ancres dans
    part2).

    Paramètres :
        connections (dict[int, set[int]]) : Les connexions parsées
            par parse(). Clé : l'ID d'une lumière ; valeur :
            l'ensemble des IDs de ses voisines.

    Retour :
        dict[int, tuple[int, int]] : Les positions relatives.
            Clé : l'ID d'une lumière ; valeur : (rangée, colonne)
            dans le repère local.

    Exemple :
        >>> connections = {7: {8, 5}, 8: {3, 6, 7}, 6: {8, 9, 5, 1},
        ...                9: {2, 4, 6}, 1: {3, 4, 6}, 4: {1, 9},
        ...                5: {2, 6, 7}, 2: {9, 5}, 3: {8, 1}}
        >>> build_positions(connections)
        {7: (0, 0), 8: (1, 0), 6: (1, 1), 9: (1, 2), 1: (2, 1), 4: (2, 2), 5: (0, 1), 2: (0, 2), 3: (2, 0)}
    """
    side = isqrt(len(connections))          # 3 sur l'exemple

    corners = []                            # les coins : degré 2
    for node, neighbors in connections.items():
        if len(neighbors) == 2:
            corners.append(node)            # → [7, 4, 2, 3]

    corner_a = corners[0]                   # A = 7
    distances_a = explore(connections, corner_a)   # 1re exploration

    corner_b = -1                           # B : le coin à distance side − 1 de A
    for corner in corners:
        if distances_a[corner] == side - 1:
            corner_b = corner               # → 2
            break

    distances_b = explore(connections, corner_b)   # 2e exploration

    positions = {}                          # les formules, pour tout le monde
    for node in connections:
        col = (distances_a[node] - distances_b[node] + side - 1) // 2
        row = distances_a[node] - col
        positions[node] = (row, col)

    return positions
    

def orient(row: int, col: int, sense: int, n: int) -> tuple[int, int]:
    """Applique une des 8 orientations possibles à une position.

    Les 8 sens d'une grille carrée : les 4 rotations (0, 90, 180
    et 270 degrés), chacune avec ou sans retournement (miroir).
    Le sens 0 est l'identité. n est le plus grand index valide
    (side - 1) : le miroir d'un index c est n - c.
    
    1. (r, c)        identité
    2. (c, n-r)      rotation 90°
    3. (n-r, n-c)    rotation 180°
    4. (n-c, r)      rotation 270°
    5. (r, n-c)      miroir horizontal
    6. (n-r, c)      miroir vertical
    7. (c, r)        transposée
    8. (n-c, n-r)    anti-diagonale
    
    Paramètres :
        row (int) : La rangée de la position à orienter.
        col (int) : La colonne de la position à orienter.
        sense (int) : Le numéro du sens, de 0 à 7.
        n (int) : Le plus grand index valide (side - 1).

    Retour :
        tuple[int, int] : La position transformée (rangée, colonne).

    Exemple :
        >>> orient(2, 1, 0, 2)
        (2, 1)
        >>> orient(2, 1, 7, 2)
        (1, 0)
    """
    if sense == 0:
        return (row, col)
    
    if sense == 1:
        return (col, n - row)
    
    if sense == 2:
        return (n - row, n - col)
    
    if sense == 3:
        return (n - col, row)
    if sense == 4:
        return (row, n - col)
    
    if sense == 5:
        return (n - row, col)
    
    if sense == 6:
        return (col, row)
    
    return (n - col, n - row) 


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
    data = {}        # dictionnaire vide, le même type que parse() retourne

    if (BASE_DIR / "input.txt").exists():
        data = parse(read_input("input.txt"))
        has_input = True
        print("Input : ", len(data), " lignes chargées")
    else:
        has_input = False
        print("Input : fichier input.txt absent, étapes 2 et 4 indisponibles")

    # --- Étape 1 (active) : l'exemple, partie 1 ---
    # print(example)
    print("Example - Part 1:", part1(example))

    # --- Étape 2 : le vrai input, partie 1 ---
    if has_input:
        print("Part 1:", part1(data))

    # --- Étape 3 : l'exemple, partie 2 ---
    print(example)
    print("Example - Part 2:", part2(example, target_1=(11, 20), target_2=(10, 22), target_3=(12, 20), light_id=7))
    
    # --- Étape 4 : le vrai input, partie 2 ---
    if has_input:
        # Les valeurs par défaut de part2() sont celles du vrai puzzle, donc on n'a pas besoin de les passer ici.
        print("Part 2:", part2(data))


# Cette condition signifie : « roule main() seulement si on lance
# ce fichier directement ». Si un autre fichier importait solution.py,
# main() ne partirait pas tout seul.
if __name__ == "__main__":
    main()