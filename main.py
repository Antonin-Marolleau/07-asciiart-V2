''' Ce code utilise le code de @Antonin-Marolleau dans son intégralité
# et est soumis aux restrictions du
# plagiat sur @Antonin-Marolleau dans son intégralité ainsi
# que du copyright ©2024-2025 pour son
# auteur @Antonin-Marolleau
 Il suit le modèle de @Daniel-Courivaud
'''

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)



def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne
     de caractères passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """

    # votre code ici
    if not s:
        return []

    c = [s[0]] #le 1er char de s est s[0], et donc
    o = [1]
    k = 1

    n = len(s)

    while k < n:
        if s[k] == s[k - 1]:
            o[-1] += 1
        else:
            c.append(s[k])
            o.append(1)
        k += 1

    return [(b, a) for a, b in list(zip(o, c))]


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de
     caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """

    #j'ai mis une 2eme fonction pour garder l'index
    def helper(s, index):
        # base
        if index >= len(s):
            return []

        char = s[index]
        count = 1

        while index + count < len(s) and s[index + count] == char:
            count += 1

        result = [(char, count)]

        # Appel récursif sur le reste de la chaîne
        return result + helper(s, index + count)

    # Appeler la fonction auxiliaire en commençant à l'index 0
    return helper(s, 0)

    # on convertit en tuples
    #return [(char, c) for char, c in k.items()]



#### Fonction principale


def main():
    """
    caca
    """
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
