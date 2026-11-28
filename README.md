# BrutForcer_PIN

`bf_pin.py` est un petit script Python de démonstration qui génère tous les codes PIN possibles pour une longueur déterminée, puis affiche celui qui correspond au PIN saisi.

Il utilise uniquement la bibliothèque standard Python et affiche les essais en couleur dans le terminal.

## Prérequis

- Python 3
- Un terminal compatible avec les couleurs ANSI

## Utilisation

Depuis le dossier contenant le script :

```bash
python bf_pin.py
```

Saisissez ensuite un mot de passe composé uniquement de chiffres :

```text
Entrez le mot de passe : 1234
```

Le script affiche la longueur détectée, puis tente successivement les valeurs possibles :

```text
Trying PIN: 0000
Trying PIN: 0001
Trying PIN: 0002
```

Lorsqu'une correspondance est trouvée, il affiche le code PIN, le nombre d'essais et la durée.

## Fonctionnement

1. Le script demande un PIN à l'utilisateur.
2. La saisie est convertie en entier puis reconvertie en texte.
3. Il détermine la longueur du PIN résultant.
4. Il parcourt les nombres de `0` à `10^longueur - 1`.
5. Chaque nombre est complété avec des zéros à gauche au format attendu.

Par exemple, pour `1234`, le script teste les 10 000 combinaisons possibles de `0000` à `9999`.

## Limites actuelles

- L'entrée ne doit contenir que des chiffres.
- Les zéros au début peuvent être perdus lors de la conversion en entier. Par exemple, `0012` est traité comme `12`, donc le script peut afficher une longueur de 2 chiffres au lieu de 4.
- Le nombre affiché dans `Essais` n'est pas encore incrémenté à chaque tentative.
- La taille maximale du PIN dépend directement du nombre de combinaisons à parcourir : la recherche devient rapidement très longue lorsque la longueur augmente.

## Avertissement

Ce projet est fourni à des fins pédagogiques et de démonstration locale. N'utilisez pas ces essais contre des services, comptes ou appareils auxquels vous n'avez pas l'autorisation explicite d'accéder.

## Auteur

- Barack BATONGO
- GitHub : https://github.com/suzybiabatwesi09-boop

Copyright 2026
