"""Advent of Code 2026 - Jour 01.

Template de départ pour chaque jour.

Utilisation :
    python day01/solution.py

Déroulement prévu par ce template :
    1. Lire le petit exemple (example.txt) et tester la solution dessus.
       La bonne réponse de l'exemple est connue : elle est dans l'énoncé.
    2. Seulement si l'exemple passe, lire le vrai input (input.txt).
       Sa réponse est inconnue : c'est elle qu'on soumet sur le site.

Organisation du code :
    - read_input() : lit un fichier texte, rien d'autre.
    - parse()      : transforme le texte brut en données utilisables.
    - part1()      : résout la partie 1 à partir des données parsées.
    - par_frequence() : fonction de tri pour part1().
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

    Pour le Jour 1, chaque ligne du texte contient un nombre :
    on convertit chaque ligne non vide en entier.

    Paramètres :
        data (str) : Le texte brut retourné par read_input().

    Retour :
        list[int] : Une liste contenant un entier par ligne non vide
                    du texte, dans le même ordre que le fichier.

    Exemple :
        >>> parse("57\n57\n55")
        [57, 57, 55]
"""
def parse(data):
    
    # Pour l'exemple du jour 1, on veut une liste de nombres entiers.
    nombres = []
    
    # On parcourt chaque ligne du texte, on convertit en int et on ajoute à la liste.
    for ligne in data.splitlines(): 
        
        # On ignore les lignes vides (ex. : à la fin du fichier).
        if ligne.strip() == "":
            continue   
            
        nombres.append(int(ligne))
        
    return nombres


def part1(lines: list[int]) -> int:
    """Compte les occurrences de chaque ID et multiplie les trois plus fréquents.

    Parcourt la liste des ID, compte combien de fois chacun
    apparaît, trie les ID par fréquence décroissante et
    multiplie les trois premiers.

    Paramètres :
        lines (list[int]) : Les données déjà parsées par parse() :
                            la liste des ID, un par ligne. Ce sont
                            soit les nombres de l'exemple, soit
                            ceux du vrai input : la fonction ne
                            fait aucune différence.

    Retour :
        int : Le produit des trois ID les plus fréquents.

    Exemple :
        Sur l'exemple de l'énoncé, les trois ID les plus
        fréquents sont 76, 57 et 43 : la fonction retourne
        76 × 57 × 43 = 186276.
    """
    
    # Création d'un dictionnaire pour compter les occurrences de chaque nombre
    occurrences = {}
    
    for nombre in lines:
        
        # On compte combien de fois chaque nombre apparaît dans la liste
        if nombre in occurrences:
            occurrences[nombre] += 1
        else:                        
            # On ajoute le nombre au dictionnaire avec une occurrence initiale de 1
            occurrences[nombre] = 1
            
    # On trie les occurrences par fréquence décroissante  
    occurrences_sorted = sorted(occurrences.items(), key=par_frequence, reverse=True)
    
    # On multiplie les 3 nombres les plus fréquents pour obtenir la réponse finale
    top_three_product = 0
    if len(occurrences_sorted) >= 3:
        
        # [0] est le nombre, [1] est la fréquence
        top_three_product = occurrences_sorted[0][0] * occurrences_sorted[1][0] * occurrences_sorted[2][0]    
    
    return top_three_product


def par_frequence(paire):
    """Retourne la fréquence contenue dans une paire (ID, fréquence).

    Cette fonction sert de critère de tri pour sorted() : elle dit
    à sorted() quelle valeur regarder pour comparer les paires.

    Paramètres :
        paire (tuple) : Une paire clé-valeur provenant du dictionnaire
                        des comptes, ex. : (57, 6), où 57 est l'ID
                        et 6 est son nombre d'apparitions.

    Retour :
        int : La fréquence, soit le deuxième élément de la paire.
    """
    
    return paire[1]


def part2(lines: list[int]) -> int:
    """Compte les occurrences de chaque ID et multiplie les trois moins fréquents.

    Même comptage que part1(), mais le tri se fait par fréquence
    croissante : on multiplie les trois premiers, c'est-à-dire
    les trois ID les plus rares de la liste.

    Paramètres :
        lines (list[int]) : Les données déjà parsées par parse() :
                            la liste des ID, un par ligne,
                            exactement comme pour part1().

    Retour :
        int : Le produit des trois ID les moins fréquents.

    Exemple :
        Sur l'exemple de l'énoncé, les trois ID les moins
        fréquents sont 45, 78 et 55 : la fonction retourne
        45 × 78 × 55 = 193050.
    """
    
    # Création d'un dictionnaire pour compter les occurrences de chaque nombre
    occurrences = {}
    
    for nombre in lines:
        
        # On compte combien de fois chaque nombre apparaît dans la liste
        if nombre in occurrences:
            occurrences[nombre] += 1
        else:                        
            # On ajoute le nombre au dictionnaire avec une occurrence initiale de 1
            occurrences[nombre] = 1
            
    # On trie les occurrences par fréquence croissante  
    occurrences_sorted = sorted(occurrences.items(), key=par_frequence)
    
    # On multiplie les 3 nombres les moins fréquents pour obtenir la réponse finale
    bottom_three_product = 0
    if len(occurrences_sorted) >= 3:
        
        # [0] est le nombre, [1] est la fréquence
        bottom_three_product = occurrences_sorted[0][0] * occurrences_sorted[1][0] * occurrences_sorted[2][0]    
    
    return bottom_three_product


def main():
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
        
    # Étape 0 : Récupération de l'exemple et du vrai input, déjà parsés
    example = parse(read_input("example.txt"))

    # Le vrai input est personnel (il est dans le .gitignore) : il peut
    # être absent, par exemple sur un clone frais du dépôt. On le
    # charge seulement s'il existe, sinon on continue avec l'exemple.
    if (BASE_DIR / "input.txt").exists():
        data = parse(read_input("input.txt"))
        print("Input : ", len(data), " lignes chargées")
    else:
        data = []
        print("Input : fichier input.txt absent, étapes 2 et 4 indisponibles")
    
    # --- Étape 1 (active) : l'exemple, partie 1 ---
    print(example)
    print("Example - Part 1:", part1(example))

    # --- Étape 2 : le vrai input, partie 1 ---
    print(data)
    print("Part 1:", part1(data))

    # --- Étape 3 : l'exemple, partie 2 ---
    print(example)
    print("Example - Part 2:", part2(example))

    # --- Étape 4 : le vrai input, partie 2 ---    
    print(data)
    print("Part 2:", part2(data))


# Cette condition signifie : « roule main() seulement si on lance
# ce fichier directement ». Si un autre fichier importait solution.py,
# main() ne partirait pas tout seul.
if __name__ == "__main__":
    main()
