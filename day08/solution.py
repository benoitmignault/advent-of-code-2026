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


def parse(data: str) -> dict:
    """Découpe le texte brut en un dictionnaire des trois informations du mot de passe.

    Chaque ligne a la forme « Clé : valeur » ; elle est coupée au premier « : » seulement,
    puis la clé et la valeur sont nettoyées avec strip(). Les trois clés attendues sont
    "Seed" (la graine, gardée en texte), "Password start" et "Password length" (converties
    en entiers). Une ligne mal formée ou une clé inconnue lève ValueError : le fichier
    doit échouer vite plutôt que de produire un dictionnaire faux.

    **Paramètres**
    data (str): Le texte brut retourné par read_input(), trois lignes « Clé : valeur ».

    **Retour**
    dict: Les informations sous les clés "seed" (str), "pass_start" (int) et "pass_length" (int).

    **Exemple**
    >>> parse("Seed: abcde\nPassword start: 60\nPassword length: 8")
    {'seed': 'abcde', 'pass_start': 60, 'pass_length': 8}
    """
    # Les informations pour récupérer le password spécial sont stockées dans un dictionnaire global
    informations = {}
    
    for line in data.splitlines():
        
        parts = line.split(":", 1) # Coupe au premier ":" pour séparer la clé et la valeur        
        # On vérifie que la ligne est bien formée avec exactement un ":" pour séparer la clé et la valeur
        if len(parts) != 2:
            raise ValueError(f"Ligne mal formée : {line}")
        
        key = parts[0].strip()
        value = parts[1].strip()

        # On vérifier que la clé est bien l'une des trois attendues
        if key == "Seed":
            seed = value
            informations["seed"] = seed
        elif key == "Password start":
            start = int(value)
            informations["pass_start"] = start
        elif key == "Password length":
            length = int(value)
            informations["pass_length"] = length
        else:
            raise ValueError(f"Clé inconnue : {key}")
    
    return informations


def part1(informations: dict) -> str:
    """Résout la partie 1 : fait grandir la graine selon l'algorithme, puis en extrait le mot de passe.

    À l'étape n, on prend les n lettres qui commencent à la position n de la chaîne,
    on les renverse et on les colle à la fin. On répète jusqu'à ce que la chaîne soit
    assez longue pour contenir le mot de passe au complet (début + longueur), puis on
    découpe le mot de passe : il commence à l'index pass_start - 1 (les positions de
    l'énoncé comptent à partir de 1, les index Python à partir de 0) et il a
    pass_length lettres.

    Attention : la fonction modifie le dictionnaire reçu — sa "seed" grossit en place.
    Il faut donc repartir d'un parse() frais pour chaque appel.

    **Paramètres**
    informations (dict): Les informations parsées par parse() : "seed" (str),
    "pass_start" (int) et "pass_length" (int).

    **Retour**
    str: Le mot de passe extrait de la chaîne étendue.

    **Exemple**
    >>> part1({"seed": "abcde", "pass_start": 60, "pass_length": 8})
    'dceacbed'
    """
    # Le compteur d'étapes : à l'étape n, on prend n lettres à partir de la position n
    niveau = 0
    # On a besoin d'un compteur pour incrémenter le nombre de char calculé à partir de la seed 
    # pour inverser ces derniers pour les coller à la fin d ela seed qui va grossir 
    # jusqu'à atteindre le nombre de char voulu
    niveau = 0 # On commence au niveau 0, c'est à dire qu'on n'a pas encore inversé de char calculé à partir de la seed
    
    
    while len(informations["seed"]) < informations["pass_start"] + informations["pass_length"]:
        niveau += 1
        # On récupère le bloc de char calculé à partir de la seed
        bloc = informations["seed"][niveau-1:niveau-1+niveau] # Debut: nombre de char récupérés = niveau
        renverse_bloc = bloc[::-1] # On inverse le bloc
        informations["seed"] += renverse_bloc # On colle le bloc inversé à la fin
        
    password = informations["seed"][informations["pass_start"]-1:informations["pass_start"] -1 + informations["pass_length"]]
    
    return password

    # On fait grandir la chaîne jusqu'à ce qu'elle contienne le mot de passe au complet
    while len(informations["seed"]) < informations["pass_start"] + informations["pass_length"]:
        niveau += 1
        # On récupère le bloc de n lettres qui commence à la position n (index n - 1)
        bloc = informations["seed"][niveau - 1:niveau - 1 + niveau]
        renverse_bloc = bloc[::-1]  # On renverse le bloc
        informations["seed"] += renverse_bloc  # On colle le bloc renversé à la fin

    # On découpe le mot de passe : début converti en index (- 1), longueur inchangée
    password = informations["seed"][informations["pass_start"] - 1:informations["pass_start"] - 1 + informations["pass_length"]]

    return password


def part2(lines: list[str]) -> int:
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
    data = {}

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