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


def part2(connections: dict[int, set[int]]) -> str:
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
    data = {}        # dictionnaire vide, le même type que parse() retourne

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