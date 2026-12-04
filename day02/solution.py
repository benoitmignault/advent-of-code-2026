"""Advent of Code 2026 - Jour 02.

Template de départ pour chaque jour.

Utilisation :
    python day02/solution.py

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
    - rearrange()  : réorganise les données pour faciliter le traitement.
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
            >>> parse("ligne 1\\nligne 2")
            ['ligne 1', 'ligne 2']
    """
        
    lettres = []
    
    # On parcourt chaque caractère du texte, et on les met dans une liste
    for caractere in data:
        lettres.append(caractere)
        
    return lettres


def part1(lines: list[str]) -> int:
    """Fait avancer le robot selon le programme et additionne les distances.

    Le chemin est le motif « roygbv » répété assez de fois pour
    couvrir tout le programme. Pour chaque lettre du programme,
    le robot avance jusqu'au prochain point de repère de cette
    couleur (une distance de 1 à 6), et la distance s'ajoute
    au total.

    Paramètres :
        lines (list[str]) : Le programme déjà parsé par parse() :
                            une lettre de couleur par élément
                            (r, o, y, g, b ou v). C'est soit le
                            programme de l'exemple, soit celui
                            du vrai input : la fonction ne fait
                            aucune différence.

    Retour :
        int : La distance totale parcourue par le robot.

    Exemple :
        >>> part1(['o', 'b', 'b', 'v', 'b'])
        16
    """
        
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


def part2(lines: list[str]) -> int:
    """Réarrange le programme au mieux, puis fait avancer le robot.

    Le programme est d'abord réarrangé par rearrange() pour que
    le robot prenne toujours, à chaque pas, l'instruction
    restante qui le fait avancer le plus loin. La distance
    totale est ensuite calculée par part1(), sur le programme
    réarrangé.

    Paramètres :
        lines (list[str]) : Le programme déjà parsé par parse() :
                            une lettre de couleur par élément,
                            exactement comme pour part1().

    Retour :
        int : La distance totale, après réarrangement du
              programme.

    Exemple :
        >>> part2(['r', 'y', 'b', 'r', 'y', 'b'])
        32
    """
          
    rearranged_program = rearrange(lines)
    
    return part1(rearranged_program)


def rearrange(lines: list[str]) -> list[str]:
    """Réarrange le programme en regroupant les lettres par priorité.

    Les lettres sont regroupées dans l'ordre PRIORITY = "rvbgyo",
    le motif « roygbv » lu à l'envers : de la couleur la plus
    éloignée à la plus proche. Pour chaque couleur, dans cet
    ordre, le programme restant est balayé au complet et toutes
    ses occurrences sont extraites, une à une, vers le nouveau
    programme.

    Le programme reçu n'est pas modifié : le travail se fait
    sur une copie (remaining = lines.copy()).

    Paramètres :
        lines (list[str]) : Le programme à réarranger : une
                            lettre de couleur par élément.

    Retour :
        list[str] : Le nouveau programme : les mêmes lettres
                    que l'original, regroupées par priorité.

    Exemple :
        >>> rearrange(['r', 'y', 'b', 'r', 'y', 'b'])
        ['r', 'r', 'b', 'b', 'y', 'y']
    """
        
    PRIORITY = "rvbgyo" # L'ordre des lettres qu'on doit trouver dans le programme correspond à l'ordre des couleurs dans le motif, mais inversé pour que la couleur la plus éloignée soit prioritaire.
     
    # On travaille sur une copie : le programme original reste intact
    remaining = lines.copy()
    
    # On initialise le programme réarrangé à une liste vide
    rearranged_program = []
    
    # On parcourt chaque lettre de l'ordre de priorité  
    for letter in PRIORITY:
        
        position = 0 # le cursor dans le chemin
        
        # Essayons d'extraire toutes les occurrences de la lettre dans le programme original, en respectant l'ordre du motif
        while position < len(remaining):          
                        
            if remaining[position] == letter:
                rearranged_program.append(letter)
                remaining.pop(position) #  On fait sauter la lettre trouvée du programme original                
                # On incrémente PAS : la lettre suivante vient de glisser à cette position, il faut la vérifier elle aussi
            else:
                position = position + 1
    
    return rearranged_program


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
