"""Advent of Code 2026 - Jour 11 : Entrepôt tentaculaire.

Le logiciel de logistique est un mini-assembleur à un seul registre,
l'accumulateur (acc). Deux formes d'instruction seulement :
acc = acc + X et acc = X - acc, chacune pouvant porter une condition
if acc < Y ou if acc > Y. Les instructions sont décodées par parse()
en listes de 5 positions [nb1, operation, nb2, signe, nb3], où acc
peut se trouver à gauche ou à droite de l'opération, et où signe et
nb3 valent None quand il n'y a pas de condition.

Partie 1 : exécuter le programme de haut en bas en partant de
acc = 2026 ; la valeur finale est l'ID d'emplacement cherché.

Partie 2 : le logiciel prend en fait un ID d'emplacement en entrée
et retourne un numéro d'article. On compte donc les valeurs de
départ qui donnent 2026, en remontant le programme à l'envers avec
des intervalles de valeurs possibles : chemin sauté si la condition
était fausse, chemin exécuté avec l'opération inversée sinon.

Utilisation :
    python day11/solution.py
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


def part2(instructions) -> int:
    """Compte les valeurs de départ qui produisent le numéro 2026.

    Le logiciel prend en fait un ID d'emplacement en entrée et
    retourne un numéro d'article. On remonte donc le programme à
    l'envers, de la dernière instruction à la première, en partant
    de l'ensemble des valeurs possibles après la fin : {2026}.

    Les valeurs possibles sont représentées par des intervalles
    (debut, fin) plutôt que valeur par valeur, parce que leur nombre
    explose sur le vrai programme. À chaque instruction remontée,
    deux chemins sont essayés : le chemin sauté, où la condition
    était fausse et la valeur n'a pas changé, et le chemin exécuté,
    où l'opération est inversée puis coupée selon la condition sur
    la valeur avant. Les intervalles sont fusionnés à chaque étape
    pour qu'aucune valeur ne soit comptée deux fois.

    Paramètres :
        instructions : liste d'instructions décodées par parse(),
            chacune de la forme [nb1, operation, nb2, signe, nb3].

    Retour :
        Nombre de valeurs de départ de l'accumulateur qui donnent
        2026 après l'exécution complète du programme.

    Exemple :
        Sur le programme d'exemple de l'énoncé, retourne 40.
    """
    intervalles = [(2026, 2026)]

    for instruction in reversed(instructions):
        nb1, operation, nb2, signe, nb3 = instruction
        avant = []

        # Chemin sauté : condition fausse, les valeurs ne changent pas
        if signe == "<":
            avant += couper(intervalles, nb3, float("inf"))
        elif signe == ">":
            avant += couper(intervalles, float("-inf"), nb3)

        # Chemin exécuté : on inverse les blocs, puis on coupe
        # selon la condition sur la valeur avant
        inverses = inverser_intervalles(intervalles, nb1, operation, nb2)
        if signe == "<":
            inverses = couper(inverses, float("-inf"), nb3 - 1)
        elif signe == ">":
            inverses = couper(inverses, nb3 + 1, float("inf"))
        avant += inverses
        intervalles = fusionner(avant)

    # On fait la somme des longueurs des intervalles pour savoir
    # combien de valeurs d'accumulateur sont possibles
    return sum(fin - debut + 1 for debut, fin in intervalles)


def fusionner(intervalles):
    """Colle les intervalles qui se touchent ou se chevauchent.

    Les intervalles sont d'abord triés par début croissant, puis
    parcourus un par un : si le bloc actuel commence avant la fin
    du dernier bloc construit, ou juste après sans trou, les deux
    sont collés en un seul bloc agrandi. Sinon, le bloc actuel est
    séparé et ajouté tel quel.

    C'est l'équivalent, pour les intervalles, du rôle du set dans la
    première version de la Partie 2 : garantir qu'aucune valeur n'est
    comptée deux fois, pour que la somme des longueurs des blocs
    donne le nombre exact de valeurs possibles.

    Paramètres :
        intervalles : liste de tuples (debut, fin), bornes incluses,
            dans n'importe quel ordre.

    Retour :
        Liste d'intervalles triés, disjoints et sans trou entre
        voisins immédiats : deux blocs voisins sont toujours séparés
        par au moins une valeur absente.

    Exemple :
        fusionner([(415, 420), (418, 424), (430, 430)])
        retourne [(415, 424), (430, 430)].
    """
    # On trie les blocs par leur début, du plus petit au plus grand
    # les blocs sont rangés par début croissant. Sans ça, impossible de savoir lesquels se touchent.
    intervalles = sorted(intervalles)
    fusionnes = []
    # déballage, comme tes instructions — chaque bloc donne son début et sa fin.
    for debut, fin in intervalles:
        # Si le dernier bloc collé touche ou recouvre celui-ci,
        # le bloc actuel commence-t-il avant la fin du dernier, ou juste après ?
        if fusionnes and debut <= fusionnes[-1][1] + 1: # Le + 1 couvre le cas « collés sans trou » : (415, 416) et (417, 420)            
            dernier_debut, dernier_fin = fusionnes[-1]
            #  le dernier bloc de la liste résultat, celui qu’on est en train de construire
            fusionnes[-1] = (dernier_debut, max(dernier_fin, fin))
        else:
            fusionnes.append((debut, fin))
            
    return fusionnes


def couper(intervalles, borne_basse, borne_haute):
    """Garde seulement la partie des intervalles entre deux bornes.

    Chaque intervalle (debut, fin) est resserré entre borne_basse et
    borne_haute : le début monte à borne_basse s'il est plus bas, la
    fin descend à borne_haute si elle est plus haute. Un intervalle
    complètement en dehors des bornes devient vide et disparaît.

    Pendant la remontée de la Partie 2, cette fonction sépare les
    valeurs selon la condition de l'instruction : le chemin sauté
    garde les valeurs où la condition est fausse, le chemin exécuté
    garde celles où elle était vraie avant l'opération.

    Paramètres :
        intervalles : liste de tuples (debut, fin), bornes incluses.
        borne_basse : plus petite valeur gardée, ou float("-inf")
            pour ne rien couper en bas.
        borne_haute : plus grande valeur gardée, ou float("inf")
            pour ne rien couper en haut.

    Retour :
        Liste d'intervalles resserrés entre les deux bornes.
        Peut être vide si aucun intervalle ne survit.

    Exemple :
        couper([(415, 424)], 420, float("inf"))
        retourne [(420, 424)].
    """
    resultat = []
    for debut, fin in intervalles:
        nouveau_debut = max(debut, borne_basse)
        nouvelle_fin = min(fin, borne_haute)
        
        if nouveau_debut <= nouvelle_fin:
            resultat.append((nouveau_debut, nouvelle_fin))
            
    return resultat


def inverser_intervalles(intervalles, nb1, operation, nb2):
    """Inverse une opération sur des intervalles de valeurs possibles.

    Pendant la remontée de la Partie 2, chaque intervalle (debut, fin)
    représente un bloc de valeurs que l'accumulateur peut avoir APRÈS
    l'instruction. Cette fonction calcule les blocs de valeurs qu'il
    pouvait avoir AVANT, en inversant l'opération sur les deux bornes.

    Les quatre cas correspondent aux deux formes d'instruction et aux
    deux opérations possibles. Le cas nb1 - acc échange les bornes,
    parce que soustraire renverse l'ordre : la plus grande valeur après
    donne la plus petite valeur avant.

    Paramètres :
        intervalles : liste de tuples (debut, fin), bornes incluses.
        nb1 : premier opérande de l'instruction, "acc" ou un nombre.
        operation : "+" ou "-".
        nb2 : deuxième opérande de l'instruction, "acc" ou un nombre.

    Retour :
        Liste d'intervalles (debut, fin) des valeurs possibles avant
        l'instruction. Les intervalles ne sont pas fusionnés ici ;
        c'est le rôle de fusionner().

    Exemple :
        inverser_intervalles([(2026, 2026)], "acc", "+", -359)
        retourne [(2385, 2385)].
    """
    resultat = []
    for debut, fin in intervalles:
        if nb1 == "acc" and operation == "+":
            resultat.append((debut - nb2, fin - nb2))
        elif nb1 == "acc" and operation == "-":
            resultat.append((debut + nb2, fin + nb2))
        elif nb2 == "acc" and operation == "+":
            resultat.append((debut - nb1, fin - nb1))
        elif nb2 == "acc" and operation == "-":
            resultat.append((nb1 - fin, nb1 - debut))
            
    return resultat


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