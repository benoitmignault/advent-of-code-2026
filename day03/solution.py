"""Advent of Code 2026 - Jour 3.

Solution for Day 3.

Utilisation :
    python day03/solution.py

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
    """Transforme le texte brut en grille de caractères (tableau 2D).

    Chaque ligne du texte devient une rangée de la grille, et chaque
    caractère de la ligne devient une case de cette rangée. On accède
    ensuite à une case avec grid[row][col] : la rangée d'abord, la
    colonne ensuite.

    Paramètres :
        data (str) : Le texte brut retourné par read_input().

    Retour :
        list[list[str]] : La grille : une liste de rangées, où chaque
                        rangée est une liste de caractères
                        ('#' pour un arbre, '.' pour du sol).

    Exemple : 
        >>> parse("#.\n.#") [['#', '.'], ['.', '#']]
    """
            
    grid = []

    for line in data.splitlines():
        row = []

        for char in line:
            row.append(char)

        grid.append(row)

    return grid


def part1(grid) -> int:    
    """Compte les carrés dont les quatre coins sont des arbres.

    Parcourt chaque case de la grille comme coin haut-gauche
    potentiel, puis essaie toutes les tailles de carré qui tiennent
    dans la grille à partir de cette case : un carré est compté
    quand les trois autres coins sont aussi des arbres.

    Paramètres :
        grid (list[list[str]]) : La grille parsée par parse() : une
                                    liste de rangées de caractères
                                    ('#' pour un arbre, '.' pour du sol).
                                    C'est soit la grille de l'exemple,
                                    soit celle du vrai input : la
                                    fonction ne fait aucune différence.

    Retour :
        int : Le nombre de carrés dont les quatre coins sont des arbres.

    Exemple :
        >>> part1([['#', '.', '#'],
                    ['.', '.', '.'],
                    ['#', '.', '#']])
        1
    """
    
    # Nombre de carré arbres rencontrés
    nb_arbre = 0
    
    # Obtenir le nombre de rangées et de colonnes de la grille
    rows = len(grid)        # nombre de rangées
    cols = len(grid[0])     # nombre de colonnes

    # Parcourir chaque ligne et chaque colonne de la grille
    for row in range(rows): # X nombre de lignes, mais ça arrête à X-1
        for col in range(cols): # Y nombre de colonnes, mais ça arrête à Y-1
            
            # ici : grid[row][col], la case courante
            # Si on a un arbre, on doit aller voir si on a un arbre à droite ou en bas
            if grid[row][col] == '#':
                
                # On calcule la taille maximale du carré que l'on peut former à partir de la case courante
                max_size = min(rows - row, cols - col)   # tailles possibles : 1 à max_size - 1
                for size in range(1, max_size):  # On commence à 1 pour ne pas compter la case courante
                    
                    # On vérifie si les trois autres coins du carré sont des arbres
                    # En bas à gauche : grid[row + size][col]
                    # En haut à droite : grid[row][col + size]
                    # En bas à droite : grid[row + size][col + size]
                    if grid[row + size][col] == '#' and grid[row][col + size] == '#' and grid[row + size][col + size] == '#':
                        nb_arbre += 1            
            
    return nb_arbre


def part2(grid) -> int:    
    """Compte les carrés dont les quatre coins sont des arbres, alignés ou tournés.

    Parcourt chaque arbre comme coin de départ, puis essaie tous les
    déplacements (dr, dc) comme premier côté. Le deuxième côté
    s'obtient en tournant le premier de 90 degrés : (dc, -dr).
    Un carré est compté quand les trois autres coins sont dans
    la grille et sont des arbres.

    Paramètres :
        grid (list[list[str]]) : La grille parsée par parse() : une
                                liste de rangées de caractères
                                ('#' pour un arbre, '.' pour du
                                sol). C'est soit la grille de
                                l'exemple, soit celle du vrai
                                input : la fonction ne fait aucune
                                différence.

    Retour :
        int : Le nombre de carrés, alignés ou tournés, dont les quatre coins sont des arbres.

    Exemple :
        >>> part2([['.', '.', '#', '.', '.'],
                ['.', '.', '.', '.', '.'],
                ['#', '.', '.', '.', '#'],
                ['.', '.', '.', '.', '.'],
                ['.', '.', '#', '.', '.']])
        1
    """
    # Nombre de carré arbres rencontrés
    nb_arbre = 0
    
    # Obtenir le nombre de rangées et de colonnes de la grille
    rows = len(grid)        # nombre de rangées
    cols = len(grid[0])     # nombre de colonnes

    # Parcourir chaque ligne et chaque colonne de la grille
    for row in range(rows): # 1re boucle : la rangée du coin de départ
        for col in range(cols): # 2e boucle : la colonne du coin de départ
            
            # ici : grid[row][col], la case courante
            # Si on a un arbre, on doit aller voir si on a un arbre à droite ou en bas
            if grid[row][col] == '#':
                
                for dr in range(rows):                   # 3e boucle : le côté descend de dr
                    # range(-4, 5)  →  -4, -3, -2, -1, 0, 1, 2, 3, 4
                    for dc in range(-cols + 1, cols):    # 4e boucle : il avance/recule de dc
                        
                        # Un carré doit bouger dans les deux directions : dr et dc ne peuvent pas être tous les deux nuls
                        if dr == 0 and dc == 0:
                            continue                     # pas de déplacement = pas un côté                    
                        
                        # Les trois autres coins, calculés une fois
                        # On tourne dans le sens des aiguilles d'une montre : 
                        # coin 1 (P), coin 2 (P + v), coin 3 (P + v + w), coin 4 (P + w)
                        row2 = row + dr                  # coin 2 : au bout du premier côté (P + v)
                        col2 = col + dc
                        row4 = row + dc                  # coin 4 : au bout du côté tourné (P + w)
                        col4 = col - dr
                        row3 = row + dr + dc             # coin 3 : le coin du fond (P + v + w)
                        col3 = col + dc - dr
                        
                        # Vérifier que les trois autres coins sont dans la grille
                        if (0 <= row2 < rows and 0 <= col2 < cols and
                            0 <= row3 < rows and 0 <= col3 < cols and
                            0 <= row4 < rows and 0 <= col4 < cols):
                            
                            # Vérifier que les trois autres coins sont des arbres
                            if (grid[row2][col2] == '#' and grid[row3][col3] == '#' and grid[row4][col4] == '#'):  
                                
                                # Ne compter le carré qu'une fois : seulement si le départ
                                # est le coin le plus haut, puis le plus à gauche, des quatre
                                # Départ (0, 1) :
                                # contre (1, 4) : rangées 0 contre 1 → 0 gagne ✔
                                # contre (4, 3) : rangées 0 contre 4 → 0 gagne ✔
                                # contre (3, 0) : rangées 0 contre 3 → 0 gagne ✔
                                # → 3 victoires : c'est LUI le plus haut → on compte
                                
                                # Départ (1, 4) :
                                # contre (4, 3) : rangées 1 contre 4 → 1 gagne ✔
                                # contre (0, 1) : rangées 1 contre 0 → 1 PERD ✗
                                # contre (3, 0) : rangées 1 contre 3 → 1 gagne ✔
                                # → une seule défaite suffit : on compte pas
                                if ((row, col) < (row2, col2) and
                                    (row, col) < (row3, col3) and
                                    (row, col) < (row4, col4)):
                                    nb_arbre += 1           
                                                
    return nb_arbre           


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
    
    # Le vrai input est personnel (il est dans le .gitignore) : il peut
    # être absent, par exemple sur un clone frais du dépôt. On le
    # charge seulement s'il existe, sinon on continue avec l'exemple.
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
