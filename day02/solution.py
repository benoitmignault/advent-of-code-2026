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

"""
    Lit un fichier texte situé dans le même dossier que solution.py.

    Paramètres :
        filename (str) : Nom du fichier à lire, sans chemin.
                         Ex. : "example.txt" ou "input.txt".

    Retour :
        str : Le contenu complet du fichier, sans les espaces ni les
              sauts de ligne au début et à la fin (strip()).

    Exemple :
        >>> texte = read_input("example.txt")
"""
def read_input(filename: str) -> str:
    return (BASE_DIR / filename).read_text(encoding="utf-8").strip()


"""
    Transforme le texte brut en une structure facile à parcourir.

    C'est ICI qu'on adapte le découpage selon le puzzle du jour :
    par lignes (défaut), par nombres, par blocs séparés par une
    ligne vide, en grille de caractères, etc.

    Paramètres :
        data (str) : Le texte brut retourné par read_input().

    Retour :
        list[str] : Une liste contenant une entrée par ligne du texte.

    Exemple :
        >>> parse("ligne 1\\nligne 2")
        ['ligne 1', 'ligne 2']
"""
def parse(data: str) -> list[str]:    
    lettres = []
    
    # On parcourt chaque caractère du texte, et on les met dans une liste
    for caractere in data:
        lettres.append(caractere)
        
    return lettres


"""
    Résout la partie 1 du puzzle.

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
def part1(lines) -> int:
    
    # Le motif qui sera un chemin en fonction de la lecture du programme
    PATTERN  = "roygbv"
    
    #roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    
    # Le chemin est le motif répété autant de fois que nécessaire pour couvrir toutes les lignes
    path = PATTERN * (len(lines) + 1)    
    
    # On initialise la position et la distance totale à 0
    position = 0 # le cursor dans le chemin
    total_distance  = 0
    
    # On parcourt chaque lettre du programme
    for letter in lines:
        
        # La distance entre l'ancienne lettre trouvé et la future lettre à trouver est 
        # le nombre de pas qu'il faut faire pour atteindre la lettre dans le chemin
        steps = 0
        
        while True:
            # Préparation de la distance totale : on incrémente la position jusqu'à ce que l'on trouve la lettre correspondante dans le chemin
            steps = steps + 1 
                       
            if path[position + steps] == letter:
                break
        
        # On met à jour la position et la distance totale pour le prochain tour de boucle
        position = position + steps
        total_distance = total_distance + steps

    return total_distance


"""
    Résout la partie 2 du puzzle.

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
def part2(lines) -> int:
    # TODO
    return 0


"""
    Point d'entrée du script : lance l'exemple, puis le vrai input.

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
def main():
    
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
    #print(example)
    #print("Example - Part 2:", part2(example))

    # --- Étape 4 : le vrai input, partie 2 ---    
    #if has_input:
        #print("Part 2:", part2(data))


# Cette condition signifie : « roule main() seulement si on lance
# ce fichier directement ». Si un autre fichier importait solution.py,
# main() ne partirait pas tout seul.
if __name__ == "__main__":
    main()
