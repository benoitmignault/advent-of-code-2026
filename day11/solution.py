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


def parse(data: str) -> list[list]:
    """Décode les instructions de l'entrepôt en listes à 5 positions.

    Chaque ligne devient une liste [nb1, operation, nb2, signe, nb3] où nb1
    ou nb2 peut être la chaîne "acc", operation vaut "+" ou "-", et signe
    vaut "<", ">" ou None quand il n'y a pas de condition. Les nombres sont
    convertis en int, y compris les négatifs.

    **Paramètres**
    data (str): Le texte brut retourné par read_input().

    **Retour**
    list[list]: La liste des instructions décodées, dans l'ordre du fichier,
    chaque instruction étant une liste de 5 éléments.

    **Exemple**
    parse("acc = acc + 48 if acc < 460\\nacc = 1538 - acc") retourne
    [["acc", "+", 48, "<", 460], [1538, "-", "acc", None, None]].
    """
    # On va stocker toutes les instructions dans une liste, chaque instruction étant elle-même une liste de chaînes de caractères.
    instructions = []
    for line in data.splitlines():
        # On va stocker chaque instruction dans une liste temporaire
        instruction = []
        parts = line.split("=")
        # Si nous avons une condition "if" dans la partie droite de l'instruction, on la sépare
        if " if " in parts[1]:
            # On sépare en deux parties : la partie avant "if" et la partie après "if"
            sous_parts = parts[1].split(" if ")
            ops_accumulateur = sous_parts[0].strip(" ")
            # Boucle d'opération : acc reste, conversion des nombres
            for op in ops_accumulateur.split(" "):
                if op in ("acc", "+", "-", "<", ">"):
                    instruction.append(op)
                else:
                    instruction.append(int(op))

            # Boucle de condition : acc exclu AVANT l'ajout, un seul append
            condition_if = sous_parts[1].strip(" ")
            for op in condition_if.split(" "):
                if op == parts[0].strip(" "):
                    continue
                if op in ("acc", "+", "-", "<", ">"):
                    instruction.append(op)
                else:
                    instruction.append(int(op))                    
        else:
            # Il n'y a pas de condition "if", on prend toute la partie droite de l'instruction            
            ops_accumulateur = parts[1].strip(" ")
            for op in ops_accumulateur.split(" "):
                # Si op est un entier, on l'ajoute comme un entier
                if op in ("acc", "+", "-", "<", ">"):
                    instruction.append(op)
                else:
                    instruction.append(int(op))
            
            # Ajouter les valeurs none par deux fois pour la condition "if" qui n'existe pas
            instruction.append(None) # La comparaison de la condition "if" n'existe pas
            instruction.append(None) # La valeur de la condition "if" n'existe pas
        
        instructions.append(instruction)
                
    return instructions


def part1(instructions: list[list]) -> int:
    """Exécute les instructions et retourne la valeur finale de l'accumulateur.

    L'accumulateur part à 2026. Pour chaque instruction, la condition est
    vérifiée si elle est présente : si elle est fausse, l'instruction est
    sautée. Sinon, l'opération est appliquée à l'accumulateur.

    **Paramètres**
    instructions (list[list]): Les instructions décodées par parse(), chacune
    étant une liste [nb1, operation, nb2, signe, nb3].

    **Retour**
    int: La valeur de l'accumulateur après la dernière instruction.

    **Exemple**
    Sur les 12 instructions de l'exemple de l'énoncé, retourne 3545.
    """    
    # On initialise l'accumulateur
    acc = 2026
    for instruction in instructions:
        # On récupère les éléments de l'instruction
        nb1, operation, nb2, signe, nb3 = instruction
        
        # On vérifie si la condition "if" est présente et si elle est vraie
        if signe is not None and nb3 is not None:
            # On vérifie la condition selon le signe
            # Si la condition n'est pas respectée, on passe à l'instruction suivante
            if signe == "<" and not (acc < nb3):
                continue
            elif signe == ">" and not (acc > nb3):
                continue
            # Si nous arrivons ici, c'est que la condition est respectée, 
            # on effectue l'opération sur l'accumulateur
            acc = appliquer_operation(acc, nb1, operation, nb2)
        
        else:            
            # Si la condition "if" n'est pas présente, on effectue l'opération sur l'accumulateur
            # Mais on doit trouver où se cache acc entre nb1 et nb2, 
            # mais opération est toujours entre les deux, donc on peut faire un test simple
            acc = appliquer_operation(acc, nb1, operation, nb2)
    
    return acc


def appliquer_operation(acc, nb1, operation, nb2):
    """Applique une opération d'instruction à l'accumulateur.

    Exactement un des deux opérandes vaut la chaîne "acc" et désigne la
    valeur courante de l'accumulateur ; l'autre est un nombre. L'ordre des
    opérandes est celui de la ligne d'origine : pour la soustraction,
    nb1 - acc et acc - nb2 sont deux opérations différentes.

    **Paramètres**
    acc (int): La valeur courante de l'accumulateur.
    nb1 (int | str): Le premier opérande, un nombre ou la chaîne "acc".
    operation (str): L'opération à appliquer, "+" ou "-".
    nb2 (int | str): Le deuxième opérande, un nombre ou la chaîne "acc".

    **Retour**
    int: La nouvelle valeur de l'accumulateur après l'opération.

    **Exemple**
    appliquer_operation(2026, 1538, "-", "acc") retourne -488.
    """
    if nb1 == "acc":
        if operation == "+":
            acc += nb2
        elif operation == "-":
            acc -= nb2
    elif nb2 == "acc":
        if operation == "+":
            acc += nb1
        elif operation == "-":
            acc = nb1 - acc  # On soustrait l'accumulateur de nb1 
            
    return acc


def part2(instructions: list[list]) -> int:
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
    # On démarre l'ensemble de valeurs possibles de l'accumulateur à 2026
    ensemble = {2026} # set() pour éviter les doublons, on ne garde que les valeurs uniques
    # On doit remonter les instructions à l'envers pour l'ensemble des possibilités
    for instruction in reversed(instructions):
        new_ensemble = set()
        nb1, operation, nb2, signe, nb3 = instruction
        # On test chacune des valeurs de ensemble pour voir 
        # si elle passe la condition "if" et appliquer l'opération et 
        # si pas de condition "if" on applique l'opération directement
        for after_acc in ensemble:
            if signe is not None and nb3 is not None:
                # Quand c'est faux, on ne fait rien, on garde la valeur de l'accumulateur
                # Chemin sauté : condition fausse, la valeur ne change pas
                if signe == "<" and not (after_acc < nb3):
                    new_ensemble.add(after_acc)
                    
                elif signe == ">" and not (after_acc > nb3):
                    new_ensemble.add(after_acc)
                    
                # Chemin exécuté : on inverse, puis on vérifie la condition
                # sur la valeur AVANT, parce qu'elle a été évaluée avant
                # l'opération dans le sens normal du programme
                before_acc = inverser_operation(after_acc, nb1, operation, nb2)
                if signe == "<" and before_acc < nb3:
                    new_ensemble.add(before_acc)
                elif signe == ">" and before_acc > nb3:
                    new_ensemble.add(before_acc)                
                
            else:
                before_acc = inverser_operation(after_acc, nb1, operation, nb2)
                new_ensemble.add(before_acc)
                
        # On met à jour l'ensemble avec les nouvelles valeurs possibles
        ensemble = new_ensemble

    return len(ensemble)  # On retourne le nombre de valeurs uniques possibles pour l'accumulateur


def inverser_operation(apres_acc, nb1, operation, nb2):
    # retourne avant_acc
    avant_acc = 0
    if nb1 == "acc":
        if operation == "+":
            avant_acc = apres_acc - nb2
        elif operation == "-":
            avant_acc = apres_acc + nb2
    elif nb2 == "acc":
        if operation == "+":
            # On inverse le signe de l'opération vue qu'on déplace nb1 pour isoler acc 
            avant_acc = apres_acc - nb1
        elif operation == "-":
            avant_acc = nb1 - apres_acc  # On soustrait l'accumulateur de nb1 
                
    return avant_acc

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
    #print(example)   
    print("Example - Part 1:", part1(example))
    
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