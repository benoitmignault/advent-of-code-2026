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
from math import isqrt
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
    
    # Poour les besoins d'un futur peut-être pas si lointain, on va travailler sur une copie de la graine, 
    # pour ne pas modifier le dictionnaire original seed.
    chaine = informations["seed"]  # On fait une copie de la graine.
    
    # On fait grandir la chaîne jusqu'à ce qu'elle contienne le mot de passe au complet
    while len(chaine) < informations["pass_start"] + informations["pass_length"]:
        niveau += 1
        # On récupère le bloc de n lettres qui commence à la position n (index n - 1)
        bloc = chaine[niveau - 1:niveau - 1 + niveau]
        renverse_bloc = bloc[::-1]  # On renverse le bloc
        chaine += renverse_bloc  # On colle le bloc renversé à la fin

    # On découpe le mot de passe : début converti en index (- 1), longueur inchangée
    password = chaine[informations["pass_start"] - 1:informations["pass_start"] - 1 + informations["pass_length"]]

    return password


def part2(informations: dict) -> str:
    """Résout la partie 2 : extrait le mot de passe à partir du début décalé de 100 000 000 000 000.

    Construire la chaîne jusqu'à cette position est impossible (elle dépasserait les
    100 000 milliards de lettres) ; chaque lettre du mot de passe est donc retrouvée
    individuellement avec letter_at(), qui remonte de copie en copie jusqu'à la graine,
    du début décalé jusqu'à la longueur demandée.

    **Paramètres**
    informations (dict): Les informations parsées par parse() : "seed" (str),
    "pass_start" (int) et "pass_length" (int).

    **Retour**
    str: Le mot de passe de la partie 2.

    **Exemple**
    >>> part2({"seed": "abcde", "pass_start": 60, "pass_length": 8})
    'edebcaac'
    """ 
    seed = informations["seed"]
    debut = informations["pass_start"] + 100000000000000
    password = ""
    # Pour cahcune des lettres du mot de passe, on appelle letter_at() pour la récupérer
    for i in range(informations["pass_length"]):
        password += letter_at(seed, debut + i)
    return password


def letter_at(seed: str, position: int) -> str:
    """Retrouve la lettre à une position de la chaîne étendue, sans jamais construire la chaîne.

    Chaque lettre au-delà de la graine a été copiée, à une étape précise, depuis une
    position plus ancienne : la fonction remonte de copie en copie jusqu'à tomber dans
    la graine. Pour une position donnée, l'étape n où elle a été collée se calcule
    directement avec isqrt (la longueur après l'étape n vaut len(seed) + n(n + 1) / 2),
    puis on ajuste n d'un cran ou deux pour tomber juste. Le rang j de la lettre dans
    le bloc de l'étape n donne alors sa position source dans le miroir : 2 * n - j.
    On recommence avec cette nouvelle position, toujours plus petite, jusqu'à la graine.

    **Paramètres**
    seed (str): La graine de départ, par exemple "abcde".
    position (int): La position cherchée, comptée à partir de 1 comme dans l'énoncé.

    **Retour**
    str: La lettre à cette position, un seul caractère.

    **Exemple**
    >>> letter_at("abcde", 10)
    'd'
    >>> letter_at("abcde", 14)
    'e'
    """
    # On remonte de copie en copie jusqu'à tomber dans la graine
    while position > len(seed):
        # On saute directement à l'étape n avec isqrt, au lieu de compter une par une
        n = isqrt(2 * (position - len(seed)))
        longueur = len(seed) + n * (n + 1) // 2
        # isqrt arrondit vers le bas : on ajuste d'un cran ou deux pour tomber juste
        while longueur < position:
            n += 1
            longueur = len(seed) + n * (n + 1) // 2
        while n > 0 and len(seed) + (n - 1) * n // 2 >= position:
            n -= 1
            longueur = len(seed) + n * (n + 1) // 2

        # Le bloc de l'étape n commence juste après la longueur d'avant
        longueur_avant = longueur - n
        j = position - longueur_avant  # Rang de la lettre dans le bloc (1 à n)
        # image (source, positions 4 à 7) :  d e a c
        # miroir (bloc collé, pos. 12 à 15) : c a e d
        position = 2 * n - j  # Position source, dans le miroir

    return seed[position - 1]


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