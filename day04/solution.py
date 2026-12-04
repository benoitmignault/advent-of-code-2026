"""Advent of Code 2026 - Jour 04.

Template de départ pour chaque jour.

Utilisation :
    python day04/solution.py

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
    """Transforme le texte brut en une structure facile à parcourir.

    C'est ICI qu'on adapte le découpage selon le puzzle du jour :
    par lignes (défaut), par nombres, par blocs séparés par une
    ligne vide, en grille de caractères, etc.

    Paramètres :
        data (str) : Le texte brut retourné par read_input().

    Retour :
        list[str] : Une liste contenant une entrée par ligne du texte.

    Exemple :
        >>> parse("ligne 1\nligne 2")
        ['ligne 1', 'ligne 2']
    """
    return data.splitlines()


def part1(lines: list[str]) -> int:
    """Calcule le nombre total d'instructions pour tous les codes-barres.

    Pour chaque code-barres de la liste, trouve son nombre minimal
    d'instructions avec min_instructions() — qui essaie les longueurs
    1, 2, 3, ... et retient la première compatible avec les lettres
    connues — puis additionne tous les minimums.

    Paramètres :
        lines (list[str]) : Les codes-barres déjà parsés par parse() :
                            un code-barres par élément. Ce sont soit
                            ceux de l'exemple, soit ceux du vrai input :
                            la fonction ne fait aucune différence.

    Retour :
        int : Le nombre total d'instructions requises pour réimprimer
              tous les codes-barres.

    Exemple :
        >>> part1(['rgbrgbrgbr', '?rv', 'o??v???y', '??bg?v??', '??b?????', '???'])
        16
    """
    total = 0

    for barcode in lines:
        total = total + min_instructions(barcode)

    return total


def is_valid(barcode: str, k: int) -> bool:
    """Vérifie si une longueur k peut produire le code-barres.

    Les positions se répartissent en k groupes (les positions
    d'un même groupe sont imprimées par la même instruction).
    Pour chaque groupe, on retient la première lettre connue
    rencontrée : toute autre lettre connue du groupe doit
    être identique, sinon il y a contradiction. Un '?' ne
    contredit jamais rien et ne remplace pas la lettre retenue.

    Paramètres :
        barcode (str) : Le code-barres à vérifier.
        k (int) : La longueur de séquence candidate.

    Retour :
        bool : True si aucune contradiction, False sinon.

    Exemple :
        >>> is_valid("rgbrgbrgbr", 3)
        True
        >>> is_valid("o??v???y", 1)
        False
    """
    for slot in range(k):
        group_letter = '?'
        #print("groupe", slot, ":")
        for i in range(slot, len(barcode), k):
            letter = barcode[i]

            if letter != '?':
                if group_letter == '?':
                    group_letter = letter
                    #print("  groupe", slot, ": lettre retenue =", letter)
                elif letter != group_letter:
                    #print("  groupe", slot, ": CONTRADICTION,", letter, "contre", group_letter)
                    return False

    return True


def min_instructions(barcode: str) -> int:
    """Trouve le plus petit nombre d'instructions pour un code-barres.

    Essaie les longueurs 1, 2, 3, ... dans l'ordre, et retourne
    la première que is_valid() accepte. La longueur égale au
    code-barres lui-même marche toujours, donc la recherche
    se termine toujours.

    Paramètres :
        barcode (str) : Le code-barres à reproduire.

    Retour :
        int : Le nombre minimal d'instructions requis.

    Exemple :
        >>> min_instructions("rgbrgbrgbr")
        3
        >>> min_instructions("?rv")
        2
    """
    for k in range(1, len(barcode) + 1):
        #print("Test longueur", k, "pour", barcode)
        if is_valid(barcode, k):
            return k
        
    return len(barcode)    

def part2(lines: list[str]) -> int:
    """Résout la partie 2 du puzzle.

    Le document entier est en fait UN seul code-barres géant :
    les sauts de ligne sont parasites. On recolle toutes les
    lignes bout à bout pour reconstituer le code-barres, puis
    on cherche son nombre minimal d'instructions avec
    min_instructions() — le même calcul qu'en partie 1, mais
    appliqué une seule fois, au géant.

    Paramètres :
        lines (list[str]) : Les données déjà parsées par parse(),
                            exactement comme pour part1().

    Retour :
        int : Le nombre minimal d'instructions requis pour
              réimprimer l'unique code-barres géant.

    Exemple :
        >>> part2(['rro??', '?g', '?g???', '??r?????', '??g?', '??', 'yy?v?o', '???v', 'b?g??', '?y??v?or', '????r?o', '??', '?????', '?r??v?r'])
        16
    """
    giant_barcode = "".join(lines)   # colle les lignes bout à bout, sans séparateur

    return min_instructions(giant_barcode)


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
    
    # exemple officiel de la Partie 2 : échantillon différent de celui de la Partie 1
    example_part2 = parse(read_input("example-part2.txt"))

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
    
    #print(is_valid("rgbrgbrgbr", 3))   # attendu : True
    #print(is_valid("rgbrgbrgbr", 2))   # attendu : False
    #print(is_valid("?rv", 1))          # attendu : False
    #print(is_valid("?rv", 2))          # attendu : True    
    #print(min_instructions("rgbrgbrgbr"))   # 3
    #print(min_instructions("?rv"))          # 2
    #print(min_instructions("o??v???y"))     # 5
    #print(min_instructions("??bg?v??"))     # 4
    #print(min_instructions("??b?????"))     # 1
    #print(min_instructions("???"))          # 1

    # --- Étape 2 : le vrai input, partie 1 ---
    if has_input:
        print("Part 1:", part1(data))

    # --- Étape 3 : l'exemple, partie 2 ---
    print(example_part2)
    print("Example - Part 2:", part2(example_part2))

    # --- Étape 4 : le vrai input, partie 2 ---
    if has_input:
        print("Part 2:", part2(data))


# Cette condition signifie : « roule main() seulement si on lance
# ce fichier directement ». Si un autre fichier importait solution.py,
# main() ne partirait pas tout seul.
if __name__ == "__main__":
    main()