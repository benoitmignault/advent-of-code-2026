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
    """Découpe le texte brut en liste de boutons, sans les crochets.

    Le texte contient les boutons entre crochets, séparés par
    des espaces (ex. : "[9] [*9] [/2]"). On sépare d'abord sur
    les espaces avec split(), puis on enlève les crochets de
    chaque morceau avec le tranchage [1:-1].

    Paramètres :
        data (str) : Le texte brut retourné par read_input().

    Retour :
        list[str] : Les boutons, un par élément, sans crochets.
                    Ex. : ['9', '*9', '/2', '1->9', 'oct', 'bksp'].

    Exemple :
        >>> parse("[9] [*9] [/2] [1->9] [oct] [bksp]")
        ['9', '*9', '/2', '1->9', 'oct', 'bksp']
    """    
    buttons = []

    for token in data.split():
        buttons.append(token[1:-1])

    return buttons


def part1(buttons: list[str]) -> int:
    """Résout la partie 1 du puzzle.

    Explore tous les nombres atteignables en au plus trois
    pressions de boutons, en partant de 0 : à chaque niveau,
    chaque bouton est appliqué à chaque nombre du niveau
    précédent avec apply_button(). Tous les nombres atteints
    sont ramassés dans un ensemble (donc sans doublons), et
    la réponse est leur somme.

    Paramètres :
        buttons (list[str]) : Les boutons du micro-ondes, déjà
                              parsés par parse() (sans crochets).
                              Ce sont soit ceux de l'exemple, soit
                              ceux du vrai input : la fonction ne
                              fait aucune différence.

    Retour :
        int : La somme de tous les nombres distincts
              atteignables en au plus trois pressions.

    Exemple :
        >>> part1(['9', '*9', '/2', '1->9', 'oct', 'bksp'])
        4268
    """    
    reached = {0} # tous les nombres atteints, sans doublons (le niveau 0)
    current = [0] # les nombres du niveau en cours itération
    
    # Utilisation du _ pour rendre la variable anonyme et inutile, on ne s'en sert pas dans la boucle
    for _ in range(3): # les 3 niveaux de pressions        
        next_level = [] # les nombres du niveau suivant
        
        for number in current:
            for button in buttons:                
                # pour chaque bouton, on calcule le nombre atteint en appuyant dessus
                next_level.append(apply_button(number, button))
        
        # on met à jour les nombres atteints et le niveau en cours, mais en ne tient pas compte des doublons, ils seront éliminés avec l'update du prochain tour
        reached.update(next_level)
        current = next_level # on passe au niveau suivant, on ne tient pas compte si il y a des doublons, ils seront éliminés avec l'update du prochain tour                      
    
    return sum(reached)


def apply_button(value: int, button: str) -> int:
    """Applique un bouton du micro-ondes de luxe sur le nombre affiché.

    Le bouton arrive sans ses crochets (le parse les a enlevés).
    Six formes possibles :
        - un nombre (ex. : "3") : il vient se coller à droite du
          nombre actuel (5 devient 53, soit value * 10 + 3) ;
        - "*A" : multiplie le nombre actuel par A ;
        - "/A" : divise le nombre actuel par A, arrondi vers le bas ;
        - "A->B" : remplace tous les chiffres A du nombre par B ;
        - "oct" : remplace le nombre par les chiffres de son
          écriture en octal, relus en décimal (123 devient 173) ;
        - "bksp" : enlève le dernier chiffre (un nombre à un seul
          chiffre devient 0).

    Paramètres :
        value (int) : Le nombre actuellement affiché.
        button (str) : Le bouton à appliquer, sans crochets.
                       Ex. : "9", "*9", "/2", "1->9", "oct", "bksp".

    Retour :
        int : Le nouveau nombre affiché après la pression du bouton.

    Exemple :
        >>> apply_button(5, "3")
        53
        >>> apply_button(123, "oct")
        173
        >>> apply_button(101, "1->9")
        909
        >>> apply_button(118, "/7")
        16
    """        
    # Nous avons 6 choix de boutons :
    # - Un nombre unique vient se coller sur le nombre actuel (ex. : 5 + 3 = 53) -> 5 x 10 + 3 = 53
    # - Une multiplication avec le symbole * en index 0 et le nombre en index de 1 jusqu'à la fin sans la fin (ex. : 5 * 3 = 15)
    # - Une division entière avec le symbole / en index 0 et le nombre en index de 1 jusqu'à la fin sans la fin (ex. : 5 / 2 = 2)
    # - Une permutation de nombre avec le symbole '->' en index du milieu avec le premier nombre devant et le second derrière, donc on change chacun des chiffres.
    # - Un chagement du nombre en octal avec le symbole 'oct'
    # - Le retrait du dernière chiffre avec le symbole 'bksp', si le nombre est à un chiffre, on retourne 0    
    
    if button == "oct":
        # oct() donne '0o173' ; [2:] enlève le préfixe, int() relit les chiffres en décimal
        return int(oct(value)[2:])
       
    if button == "bksp":
        # la division entière jette le dernier chiffre ; 5 // 10 = 0, ton cas spécial est gratuit
        return value // 10  
    
    # Est-ce que '->' existe dans le string du bouton ? Si oui, on fait une permutation de chiffres
    if "->" in button:
        # '1->9' → ['1', '9']
        parts = button.split("->")        
        return int(str(value).replace(parts[0], parts[1]))
    
    if button[0] == "*":
        return value * int(button[1:])
    
    if button[0] == "/":
        # // = division arrondie vers le bas, comme l'énoncé
        return value // int(button[1:])   
    
    # sinon, c'est le bouton-chiffre : isdigit() l'aurait confirmé
    return value * 10 + int(button)


def part2(buttons: list[str]) -> int:
    """Résout la partie 2 du puzzle.

    Même exploration que la partie 1, mais sans limite de
    pressions : on continue niveau par niveau tant qu'il se
    découvre des nombres nouveaux. L'écran affiche au plus
    quatre chiffres : si un bouton ferait dépasser 9999, il
    ne fait rien (la valeur reste inchangée). Quand un niveau
    complet ne produit aucun nombre nouveau, tout ce qui est
    atteignable a été atteint, et la réponse est la somme des
    nombres distincts ramassés.

    Paramètres :
        buttons (list[str]) : Les boutons du micro-ondes, déjà
                              parsés par parse() (sans crochets),
                              les mêmes qu'en partie 1.

    Retour :
        int : La somme de tous les nombres distincts
              atteignables en un nombre quelconque de
              pressions de boutons.

    Exemple :
        >>> part2(['9', '*9', '/2', '1->9', 'oct', 'bksp'])
        35332647
    """
    reached = {0} # tous les nombres atteints, sans doublons (le niveau 0)
    current = [0] # les nombres du niveau en cours itération
    
    while current: # tant qu'il y a des nombres à traiter
        
        # les nombres du niveau suivant
        next_level = set()
        
        for number in current:
            for button in buttons:   
                
                # On répupère le nombre atteint en appuyant sur le bouton
                candidate  = apply_button(number, button)
                
                # On vérifie si le nombre dépasse 9999, si oui, on retourne l'ancien nombre  
                if candidate > 9999:        # l'écran a 4 chiffres : le bouton ne fait rien
                    candidate = number
                    
                if candidate not in reached:   # on garde seulement le nouveau
                    next_level.add(candidate)
        
        
        reached.update(next_level)
        current = next_level # Pour le prochain tour de boucle
    
    return sum(reached)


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