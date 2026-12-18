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
from collections import deque
import heapq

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


def parse(data: str) -> dict[str, tuple[list[str], list[str]]]:
    """Lit le schéma des pièces.

    Paramètres :
        data : le texte complet du schéma
    Retour :
        un dictionnaire nom -> (plan récursif, dessin ordinaire)
    """
    pieces = {}
    # On enlève les lignes vides : il ne reste que les en-têtes et les dessins
    lignes = [ligne for ligne in data.splitlines() if ligne.strip() != ""]
    i = 0
    while i < len(lignes):
        # En-tête de la forme Room "T": — le nom est entre les guillemets
        nom = lignes[i].split('"')[1]
        
        # La taille se lit sur la première ligne du plan récursif :
        # 5 dans l'exemple, 19 dans le vrai input
        taille = len(lignes[i + 1])
        
        # Les "taille" lignes suivantes : le plan récursif (noms de pièces)
        recursif = lignes[i + 1:i + 1 + taille]
        
        # Les "taille" lignes d'après : le dessin ordinaire (murs et planchers)
        ordinaire = lignes[i + 1 + taille:i + 1 + 2 * taille]
        pieces[nom] = (recursif, ordinaire)
        
        # On saute à la pièce suivante : 1 en-tête + 2 dessins
        i += 1 + 2 * taille
        
    return pieces


def portes(taille):
    """Donne les positions des 4 portes d'une pièce.

    Paramètres :
        taille : le côté de la pièce (5 ou 19)
    Retour :
        un dictionnaire côté -> (row, col), porte au milieu de chaque côté
    """
    milieu = taille // 2
    
    return {
        "N": (0, milieu),            # haut, au centre
        "S": (taille - 1, milieu),   # bas, au centre
        "W": (milieu, 0),            # gauche, au milieu
        "E": (milieu, taille - 1),   # droite, au milieu
    }


def couts_niveau0(ordinaire):
    """Calcule les coûts de traversée d'une pièce ordinaire, porte à porte.

    C'est le niveau 0 : on marche pour vrai, case par case, sur les planchers.
    Un BFS (parcours en largeur) depuis chaque porte donne le chemin le plus
    court vers les autres portes, parce que chaque pas coûte 1.

    Paramètres :
        ordinaire : le dessin ordinaire, liste de chaînes de # et de .
    Retour :
        un dictionnaire (départ, arrivée) -> coût en pas,
        None si la porte d'arrivée est inatteignable
    """
    taille = len(ordinaire)
    positions_portes = portes(taille)
    couts = {}
    
    # Un BFS par porte de départ
    for depart, position_depart in positions_portes.items():
        # distances : le prix le plus court connu pour chaque case atteinte
        distances = {position_depart: 0}
        # La file du BFS : on traite les cases dans l'ordre d'arrivée,
        # donc par distance croissante depuis la porte de départ
        file = deque([position_depart])
        
        while file:
            row, col = file.popleft()
            # Les 4 voisins : haut, bas, gauche, droite
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                voisin = (row + dr, col + dc)
                # Hors de la pièce : on ignore
                if not (0 <= voisin[0] < taille and 0 <= voisin[1] < taille):
                    continue
                # Un mur : on ne peut pas marcher dessus
                if ordinaire[voisin[0]][voisin[1]] != ".":
                    continue
                # Déjà atteint par un chemin aussi court ou plus court
                if voisin in distances:
                    continue
                # Première fois qu'on atteint cette case : c'est le plus court
                distances[voisin] = distances[(row, col)] + 1
                file.append(voisin)
                
        # On lit le prix pour chaque porte d'arrivée
        for arrivee, position_arrivee in positions_portes.items():
            if arrivee != depart:
                # .get retourne None si la porte n'a jamais été atteinte
                couts[(depart, arrivee)] = distances.get(position_arrivee)
                
    return couts


def couts_niveau(recursif, couts_sous):
    """Calcule les coûts de traversée d'une pièce, à partir du niveau en dessous.

    La pièce contient des sous-chambres disposées selon son plan récursif.
    Traverser une sous-chambre coûte le prix déjà calculé au niveau en
    dessous, qui varie selon les portes : c'est un Dijkstra, pas un BFS.
    Un état, c'est (row, col, côté) : « je suis à telle porte de telle
    sous-chambre du plan ».

    Paramètres :
        recursif : le plan récursif, liste de chaînes de noms de pièces
        couts_sous : les coûts porte-à-porte du niveau en dessous,
                     par modèle de pièce
    Retour :
        un dictionnaire (départ, arrivée) -> coût,
        None si la traversée est impossible à ce niveau
    """
    taille = len(recursif)
    milieu = taille // 2
    # Les 4 portes extérieures de la grande pièce : ce sont les portes
    # des sous-chambres du milieu de chaque bord du plan
    externes = {
        "N": (0, milieu, "N"),
        "S": (taille - 1, milieu, "S"),
        "W": (milieu, 0, "W"),
        "E": (milieu, taille - 1, "E"),
    }
    # La porte opposée, pour entrer dans la sous-chambre voisine :
    # on sort par la droite d'une pièce, on entre par la gauche de la suivante
    oppose = {"N": "S", "S": "N", "W": "E", "E": "W"}
    # Le déplacement dans le plan pour passer à la sous-chambre voisine
    delta = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}
    couts = {}
    # Un Dijkstra par porte extérieure de départ
    for depart, etat_depart in externes.items():
        distances = {etat_depart: 0}
        # Le tas de priorité : on explore toujours l'état le moins cher
        tas = [(0, etat_depart)]
        while tas:
            distance, etat = heapq.heappop(tas)
            # Entrée périmée du tas : on a déjà trouvé moins cher pour cet état
            if distance != distances.get(etat):
                continue
            row, col, cote = etat
            modele = recursif[row][col]
            # Depuis cette porte, on peut traverser la sous-chambre
            # vers chacune de ses 3 autres portes
            for autre in "NSWE":
                if autre == cote:
                    continue
                # Le prix de la traversée, calculé au niveau en dessous
                cout = couts_sous[modele].get((cote, autre))
                # None : cette traversée est impossible, mouvement inexistant
                if cout is None:
                    continue
                # Mouvement 1 : arriver à l'autre porte de la même sous-chambre
                etat_porte = (row, col, autre)
                nouvelle = distance + cout
                if nouvelle < distances.get(etat_porte, float("inf")):
                    distances[etat_porte] = nouvelle
                    heapq.heappush(tas, (nouvelle, etat_porte))
                # Mouvement 2 : un pas de plus vers la sous-chambre voisine,
                # on arrive à sa porte opposée
                dr, dc = delta[autre]
                row_voisin, col_voisin = row + dr, col + dc
                if 0 <= row_voisin < taille and 0 <= col_voisin < taille:
                    etat_voisin = (row_voisin, col_voisin, oppose[autre])
                    nouvelle = distance + cout + 1
                    if nouvelle < distances.get(etat_voisin, float("inf")):
                        distances[etat_voisin] = nouvelle
                        heapq.heappush(tas, (nouvelle, etat_voisin))
        # On lit le prix pour chaque porte extérieure d'arrivée
        for arrivee, etat_arrivee in externes.items():
            if arrivee != depart:
                couts[(depart, arrivee)] = distances.get(etat_arrivee)
    return couts


def part1(pieces):
    """Calcule le chemin le plus court de gauche à droite dans l'atelier.

    On part des pièces ordinaires (niveau 0), puis on monte niveau par
    niveau : huit expansions récursives plus le déploiement ordinaire
    font neuf montées. À chaque niveau, on ne garde que les coûts
    porte-à-porte de chaque modèle, jamais la carte géante.

    Paramètres :
        pieces : les pièces de l'atelier
    Retour :
        le nombre de pas du chemin le plus court, de la gauche à la droite
    """
    couts = {}
    for nom, (recursif, ordinaire) in pieces.items():
        couts[nom] = couts_niveau0(ordinaire)
    # Les montées : chaque niveau réutilise les coûts du niveau en dessous
    for niveau in range(9):
        nouveaux_couts = {}
        for nom, (recursif, ordinaire) in pieces.items():
            nouveaux_couts[nom] = couts_niveau(recursif, couts)
        couts = nouveaux_couts
        # Trace de vérification : sur l'exemple, 40 puis ... 19472200
        print(niveau + 1, couts["T"][("W", "E")])
    # La réponse : traverser la pièce T de gauche à droite au sommet
    return couts["T"][("W", "E")]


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
    # if has_input:
        # print("Part 1:", part1(data))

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