"""Advent of Code 2026 - Jour 7 : Coulées de lave.

Des lieux sont définis par des instructions : position directe ("X is at
123,456"), position relative à un autre lieu ("Y is -2,+8 from X") ou point
milieu de deux lieux ("Z is between X and Y"). Certaines instructions sont
des leurres qui ne se résolvent jamais.

Partie 1 : propager les positions connues dans les instructions en attente,
passe après passe, jusqu'à résoudre la position de SHOVEL. La boucle
s'arrête sur l'objectif atteint, pas sur l'épuisement des instructions.

Partie 2 : la position de X exige de résoudre les 802 instructions comme un
système d'équations simultanées, par élimination de Gauss en arithmétique
exacte (Fraction). Fermée le 7 décembre avec la Partie 1 seulement, puis
reprise et résolue le 17 décembre après le Jour 12, dont la dernière étoile
exigeait celle-ci. Attention : les définitions répétées d'un même nom sont
des équations distinctes, il faut garder toutes les lignes.

Utilisation :
    python day07/solution.py
"""
from pathlib import Path
from fractions import Fraction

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


def parse(data: str) -> tuple[dict[str, tuple[int, int]], dict[str, tuple]]:
    """Découpe les instructions de localisation en deux dictionnaires.

    Chaque ligne du texte décrit un lieu sous une de trois formes :
    une coordonnée directe ("X is at 123,456"), un décalage depuis
    un autre lieu ("Y is -2,+8 from X") ou le point milieu entre
    deux lieux ("Z is between X and Y"). Les coordonnées directes
    sont connues immédiatement ; les deux autres formes sont mises
    en attente, car elles dépendent de lieux peut-être pas encore
    connus.

    Paramètres :
        data (str) : Le texte brut retourné par read_input().

    Retour :
        tuple[dict[str, tuple[int, int]], dict[str, tuple]] : Un
            tuple de deux dictionnaires :
            - positions : les lieux connus, nom -> (x, y).
            - pending : les lieux en attente, nom -> un tuple dont
              le premier élément est le genre : ("from", référence,
              dx, dy) ou ("between", lieu1, lieu2).

    Exemple :
        >>> positions, pending = parse("A is at 10,20\nB is +1,-2 from A\nD is between A and B")
        >>> positions
        {'A': (10, 20)}
        >>> pending
        {'B': ('from', 'A', 1, -2), 'D': ('between', 'A', 'B')}
    """
    # Création d'un dictionnaire vide pour stocker les positions des caractères déjà connues
    positions = {}
    
    # Création d'un dictionnaire vide pour stocker les positions des caractères pa sencore connus mais avec des indications
    pending = {}
    
    for line in data.splitlines():
        # Scénario 1 où la coordonnée est donnée directement
        if " is at " in line:
            parts = line.split(" is at ")       # ["A", "10606,13707"]
            name = parts[0]
            coords = parts[1].split(",")        # ["10606", "13707"]
            positions[name] = (int(coords[0]), int(coords[1]))

        elif " is between " in line:
            parts = line.split(" is between ")  # ["D", "E and B"]
            name = parts[0]
            rest = parts[1].split(" and ")      # ["E", "B"]
            pending[name] = ("between", rest[0], rest[1]) # Un tuple de plusieurs types

        elif " is " in line:
            parts = line.split(" is ")          # ["B", "+17,-161 from A"]
            name = parts[0]
            rest = parts[1].split(" from ")     # ["+17,-161", "A"]
            offset = rest[0].split(",")         # ["+17", "-161"]
            pending[name] = ("from", rest[1], int(offset[0]), int(offset[1])) # Un tuple de plusieurs types

    return positions, pending


def parse_instructions(data: str) -> list[tuple]:
    """Lit toutes les instructions, doublons compris.

    Contrairement à parse(), qui range par nom dans des dictionnaires
    et écrase les définitions répétées, cette fonction garde chaque
    ligne : la Partie 2 a besoin du système d'équations complet.

    Paramètres :
        data (str) : Le texte brut retourné par read_input().
    Retour :
        list[tuple] : Une instruction par élément :
            (nom, "at", x, y), (nom, "from", référence, dx, dy)
            ou (nom, "between", lieu1, lieu2).
    """
    instructions = []
    for line in data.splitlines():
        if " is at " in line:
            parts = line.split(" is at ")
            coords = parts[1].split(",")
            instructions.append((parts[0], "at", int(coords[0]), int(coords[1])))
        elif " is between " in line:
            parts = line.split(" is between ")
            rest = parts[1].split(" and ")
            instructions.append((parts[0], "between", rest[0], rest[1]))
        elif " is " in line:
            parts = line.split(" is ")
            rest = parts[1].split(" from ")
            offset = rest[0].split(",")
            instructions.append((parts[0], "from", rest[1], int(offset[0]), int(offset[1])))
    return instructions


def part1(positions: dict[str, tuple[int, int]], pending: dict[str, tuple]) -> str:
    """Résout la partie 1 : trouve les coordonnées de SHOVEL en déléguant à resolve() avec la cible "SHOVEL".

    **Paramètres**
    positions (dict[str, tuple[int, int]]): Les lieux déjà connus, nom → coordonnées (x, y).
    pending (dict[str, tuple]): Les instructions en attente, nom → tuple d'instruction ("from", ...) ou ("between", ...).

    **Retour**
    str: Les coordonnées de SHOVEL au format "x,y".

    **Exemple**
    >>> positions = {'A': (10606, 13707), 'E': (10379, 13888), 'F': (9960, 13817)}
    >>> pending = {'B': ('from', 'A', 17, -161), 'C': ('from', 'D', -91, 60), 'G': ('from', 'H', 0, 0),
    ... 'SHOVEL': ('between', 'F', 'C'), 'D': ('between', 'E', 'B')}
    >>> part1(positions, pending)
    '10185,13797'
    """
    return resolve(positions, pending, "SHOVEL")  


def part2(instructions: list[tuple]) -> str:
    """Calcule les coordonnées du X à partir des instructions parsées.

    Chaque instruction est une équation :
        positions : A = (123, 456)
        pending "from" : B - A = (-2, +8)
        pending "between" : 2C - A - B = (0, 0)
    La propagation de la Partie 1 ne peut pas atteindre X, parce que
    les chaînes se mordent la queue. On résout donc le système complet
    par élimination : chaque équation sert à exprimer une inconnue en
    fonction des autres, jusqu'à ce qu'il ne reste que des inconnues
    libres, qu'on fixe à zéro — X est déterminé malgré elles.

    **Paramètres** :
        instructions : la liste des instructions, chaque instruction est un tuple.
    Retour :
        les coordonnées du X, sous la forme "x,y"
    """
    # --- Étape 1 : transformer chaque instruction en équation ---
    equations = []
    noms = set()
    for info in instructions:
        nom = info[0]
        noms.add(nom)
        if info[1] == "at":
            # A = (123, 456)
            _, _, x, y = info
            equations.append(({nom: Fraction(1)}, (Fraction(x), Fraction(y))))
        elif info[1] == "from":
            # B - A = (-2, +8)
            _, _, reference, dx, dy = info
            noms.add(reference)
            equations.append(({nom: Fraction(1), reference: Fraction(-1)},
                            (Fraction(dx), Fraction(dy))))
        else:
            # 2C - A - B = (0, 0), parce que C = (A + B) / 2
            _, _, a, b = info
            noms.add(a)
            noms.add(b)
            equations.append(({nom: Fraction(2), a: Fraction(-1), b: Fraction(-1)},
                            (Fraction(0), Fraction(0))))

    # --- Étape 2 : élimination ---
    # pivots[nom] = l'équation qui exprime ce nom en fonction des autres,
    # avec un coefficient de 1 devant le nom
    pivots = {}
    for coefficients, membre_droite in equations:
        coefficients = dict(coefficients)
        membre_droite = list(membre_droite)
        # Tant que l'équation contient un nom déjà exprimé,
        # on remplace ce nom par son expression : c'est la substitution
        while True:
            connus = [nom for nom in coefficients if nom in pivots]
            if not connus:
                break
            # On substitue d'abord l'expression la plus courte,
            # pour garder les équations petites
            nom = min(connus, key=lambda n: len(pivots[n][0]))
            facteur = coefficients.pop(nom)
            coeffs_pivot, droite_pivot = pivots[nom]
            for autre, coeff in coeffs_pivot.items():
                if autre == nom:
                    continue
                coefficients[autre] = coefficients.get(autre, Fraction(0)) - facteur * coeff
                if coefficients[autre] == 0:
                    del coefficients[autre]
            membre_droite[0] -= facteur * droite_pivot[0]
            membre_droite[1] -= facteur * droite_pivot[1]
            
        # S'il reste des inconnues, cette équation exprime l'une d'elles :
        # on divise tout pour mettre un coefficient de 1 devant elle
        if coefficients:
            nom = min(coefficients)
            facteur = coefficients[nom]
            coefficients = {n: c / facteur for n, c in coefficients.items()}
            membre_droite = (membre_droite[0] / facteur, membre_droite[1] / facteur)
            pivots[nom] = (coefficients, membre_droite)

    # --- Validation : X doit être déterminé par le système ---
    # On déplie l'expression de X en remplaçant chaque nom pivoté par
    # son expression, jusqu'à ne garder que les variables libres.
    # S'il reste un coefficient libre non nul, la valeur de X dépend
    # d'un choix arbitraire : on refuse de retourner une coordonnée.
    def coefficients_libres(nom, memo):
        if nom not in pivots:
            # Variable libre : elle se représente elle-même
            return {nom: Fraction(1)}
        if nom in memo:
            return memo[nom]
        coefficients, _ = pivots[nom]
        resultat = {}
        for autre, coeff in coefficients.items():
            if autre == nom:
                continue
            for libre, c in coefficients_libres(autre, memo).items():
                resultat[libre] = resultat.get(libre, Fraction(0)) - coeff * c
                if resultat[libre] == 0:
                    del resultat[libre]
        memo[nom] = resultat
        return resultat

    if coefficients_libres("X", {}):
        raise ValueError("X n'est pas déterminé de façon unique par les instructions")

    # --- Étape 3 : relecture des valeurs ---
    # Les noms sans pivot sont libres : on les fixe à zéro.
    # X est déterminé par le système, donc sa valeur ne dépend pas d'eux.
    valeurs = {nom: (Fraction(0), Fraction(0)) for nom in noms}
    
    # On relit les expressions jusqu'à ce que tout se stabilise :
    # chaque nom exprimé vaut son membre de droite moins les autres termes
    for _ in range(len(pivots) + 2):
        for nom, (coefficients, membre_droite) in pivots.items():
            x, y = membre_droite
            for autre, coeff in coefficients.items():
                if autre != nom:
                    x -= coeff * valeurs[autre][0]
                    y -= coeff * valeurs[autre][1]
            valeurs[nom] = (x, y)

    x, y = valeurs["X"]
    return f"{x},{y}"


def resolve(positions: dict[str, tuple[int, int]], pending: dict[str, tuple], target: str) -> str:
    """Résout les instructions en attente, passe par passe, jusqu'à ce que la position du lieu cible soit connue.

    À chaque passe, chaque instruction dont les lieux de référence sont déjà connus est calculée :
    "from" ajoute le décalage (dx, dy) aux coordonnées du lieu de référence, "between" calcule le
    point milieu entre les deux lieux de référence. Le lieu résolu passe de pending à positions.
    Les instructions dont les références sont inconnues (ou ne le seront jamais, comme celles qui
    dépendent de H) sont simplement sautées ; la boucle s'arrête dès que la cible est connue.

    **Paramètres**
    positions (dict[str, tuple[int, int]]): Les lieux déjà connus, nom → (x, y) ; grossit pendant la résolution.
    pending (dict[str, tuple]): Les instructions en attente, nom → tuple ("from", ...) ou ("between", ...) ;
    rapetisse pendant la résolution.
    target (str): Le nom du lieu cherché, par exemple "SHOVEL" (partie 1) ou "X" (partie 2).

    **Retour**
    str: Les coordonnées du lieu cible au format "x,y".

    **Exemple**
    >>> positions = {'A': (10606, 13707), 'E': (10379, 13888), 'F': (9960, 13817)}
    >>> pending = {'B': ('from', 'A', 17, -161), 'C': ('from', 'D', -91, 60), 'G': ('from', 'H', 0, 0),
    ... 'SHOVEL': ('between', 'F', 'C'), 'D': ('between', 'E', 'B')}
    >>> resolve(positions, pending, "SHOVEL")
    '10185,13797'
    """
    # On continue à résoudre les instructions tant que la position de "target" n'est pas connue
    previous_pending_count = None
    while target not in positions:        
        # On vérifie si on a fait des progrès : si le nombre d'instructions en attente n'a pas diminué, on ne pourra jamais résoudre la cible
        if len(pending) == previous_pending_count:
            raise ValueError(f"Cannot resolve target {target!r}: no progress")
        
        previous_pending_count = len(pending)
        # On prend une liste des noms des instructions en attente pour éviter de modifier le dictionnaire pendant l'itération
        for name in list(pending):
            instruction = pending[name]
            # On vérifie le type d'instruction et on calcule la position si possible
            # Soit on a une instruction de type "from" (décalage depuis un autre lieu)
            if instruction[0] == "from":
                # On vérifie si le lieu de référence est déjà connu
                if instruction[1] in positions:
                    # On récupère les coordonnées du lieu de référence
                    ref_x = positions[instruction[1]][0]
                    ref_y = positions[instruction[1]][1]
                    # On récupère les décalages dx et dy
                    dx, dy = instruction[2], instruction[3]
                    # On calcule la position du lieu en attente et on l'ajoute aux positions connues
                    positions[name] = (ref_x + dx, ref_y + dy)
                    del pending[name]
                
            # Ou bien on a une instruction de type "between" (point milieu entre deux lieux)
            elif instruction[0] == "between":                 
                # On vérifie si les deux lieux de référence sont déjà connus
                if instruction[1] in positions and instruction[2] in positions:                    
                    # On récupère les coordonnées des deux lieux de référence
                    x1, y1 = positions[instruction[1]]
                    x2, y2 = positions[instruction[2]]
                    # On calcule la position du lieu en attente comme le point milieu entre les deux lieux de référence
                    positions[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
                    del pending[name]
                    
    # On retourne la position de "target" une fois qu'elle est connue 
    x, y = positions[target]        
    return f"{x},{y}"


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
    positions_ex, pending_ex = parse(read_input("example.txt"))

    # Le vrai input est personnel (il est dans le .gitignore) : il peut
    # être absent, par exemple sur un clone frais du dépôt. On le
    # charge seulement s'il existe, sinon on continue avec l'exemple.
    has_input = False
    position_data = {}
    pending_data = {}
    instructions = []

    if (BASE_DIR / "input.txt").exists():
        position_data, pending_data = parse(read_input("input.txt"))
        instructions = parse_instructions(read_input("input.txt"))
        has_input = True
    else:
        has_input = False

    # --- Étape 1 (active) : l'exemple, partie 1 ---
    print(positions_ex, pending_ex)
    print("Example - Part 1:", part1(positions_ex, pending_ex))

    # --- Étape 2 : le vrai input, partie 1 ---
    if has_input:
        print("Part 1:", part1(position_data, pending_data))

    # --- Étape 3 : l'exemple, partie 2 ---
    # Il n'y a pas de partie 2 dans cet exemple, mais si c'était le cas, on la testerait ici :
    # Parce que la position X n'existe pas dans l'exemple, on ne peut pas la résoudre. 
    # On pourrait commenter la ligne suivante pour éviter l'erreur.
    # print("Example - Part 2:", part2(positions_ex, pending_ex))

    # --- Étape 4 : le vrai input, partie 2 ---
    # X est déterminé par le système complet des 802 instructions,
    # résolu par élimination dans part2(). L'exemple n'a pas de X,
    # donc pas d'étape exemple pour la partie 2.
    if has_input:
        print("Part 2:", part2(instructions))


# Cette condition signifie : « roule main() seulement si on lance
# ce fichier directement ». Si un autre fichier importait solution.py,
# main() ne partirait pas tout seul.
if __name__ == "__main__":
    main()