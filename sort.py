
from math import floor
import random

def generate_random_array(debug=False, N=21):
    """Renvoie un tableau contenant toutes les valeurs entières de 0 (inclus)
    à N (exclus) rangées dans un ordre aléatoire

    Args:
        debug (boolean): quand debug est vrai, la fonction renvoie toujours le
                         même tableau afin de simplifier le débogage de vos
                         algorithmes de tri
        N (int): la taille du tableau à renvoyer

    Returns:
        list[int]: un tableau d'entiers, de taille N, non ordonné
    """

    if debug:
        return [3, 9, 7, 1, 6, 2, 8, 4, 5, 0]

    array = list(range(0, N))
    random.shuffle(array)

    return array


def swap(tab, i, j):
    """Échange la place des éléments aux indices i et j du tableau"""
    tab[i], tab[j] = tab[j], tab[i]


def bubble(T):
    """Trie le tableau en déplaçant les plus grosses valeurs vers la fin du
    tableau, un peu comme des bulles dans l'eau qui remonteraient à la
    surface"""
    for i in range(len(T)-1, 0, -1):
        for j in range(i):
            if T[j+1] < T[j]:
                swap(T, j+1, j)
    return T


def insertion(T):
    """Trie le tableau en plaçant l'élément courant à la bonne place dans
    le sous-tableau déjà trié"""

    for i in range(1, len(T)):
        x = T[i]
        j = i
        while j>0 and T[j-1] > x:
            T[j] = T[j-1]
            j = j-1
        T[j] = x
    return T


def selection(T):
    """Trie le tableau en cherchant le plus petit élément à mettre dans la
    première case, puis le second plus petit à mettre dans la seconde case,
    etc"""
    
    N = len(T)
    for i in range(0, N-1):
        min = i
        for j in range(i+1, N):
            if T[j] < T[min]:
                min = j 
        if min!=i:
            swap(T, i, min)
    return T


def merge_sort(tab):
    """Trie le tableau via le principe de « diviser pour mieux régner »
    avec l'intelligence du tri qui se trouve au moment de la fusion"""

    # Traite le cas d'une liste vide ou de taille 1
    if  len(tab)<= 1:
        return tab
    
    # Sinon, effectue le tri fusion
    milieu = floor(len(tab)/2)
    gauche, droite = tab[0:milieu], tab[milieu:len(tab)]
    gauche = merge_sort(gauche)
    droite = merge_sort(droite)

    # Une fois droite et gauche triées, on les fusionne
    return merge(gauche, droite)    


def merge(tab1, tab2):
    res = list()

    # Remplit res à partir du premier élement de tab1 et tab2, en choisissant toujours
    # le plus petit des deux, et en l'enlevant de tab1 ou tab2 une fois intégré à res.
    # Boucle jusqu'à ce que tab1 ou tab2 soit vide.
    while len(tab1) > 0 and len(tab2) > 0:
        if tab1[0] <= tab2[0]:
            res.append(tab1[0])
            tab1.pop(0)
        else:
            res.append(tab2[0])
            tab2.pop(0)
    
    # Si tab2 a été vidé mais qu'il reste des élements dans tab1, on finit de les vider
    while len(tab1) > 0:
        res.append(tab1[0])
        tab1.pop(0)
    
    # De même pour le cas inverse
    while len(tab2) > 0:
        res.append(tab2[0])
        tab2.pop(0)
    
    return res


def quick_sort(tab, first=None, last=None):
    """Divise le tableau en deux, trie chacune des sous-parties et fusionne
    intelligemment les deux sous-parties triées. L'intelligence se trouve
    dans la division du tableau."""
    if first==None:
        first = 0
    
    if last==None:
        last=len(tab)-1

    if first < last:
        index_pivot = partition(tab, first, last)
        quick_sort(tab, first, index_pivot-1)
        quick_sort(tab, index_pivot+1, last)


def partition(tab, first, last):
    pivot = tab[last]
    index_frontiere = first - 1

    for j in range(first, last):
        if tab[j] <= pivot:
            index_frontiere += 1
            swap(tab, index_frontiere, j)
    
    swap(tab, index_frontiere+1, last)

    return index_frontiere+1
