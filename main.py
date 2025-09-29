"""Encoder une chaine de caractères par une liste de tuples"""

#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne 
    de caractères passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    l = []
    c = [s[0]]
    o = [1]
    for i in range (1,len(s)):
        if s[i] == s[i-1] :
            o[-1] += 1
        else:
            c.append(s[i])
            o.append(1)
    n = len(c)
    for k in range (n):
        l.append((c[k],o[k]))
    return l


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de 
    caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if s == "":
        return []
    if len(s) == 1 :
        return [(s[0],1)]
    l = artcode_r(s[1:])
    if s[0] == l[0][0] :
        return [(s[0],l[0][1]+1)] + l[1:]
    return [(s[0],1)] + l

#### Fonction principale


def main():
    """teste"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
