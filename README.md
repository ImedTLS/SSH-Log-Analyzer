# Analyseur de logs SSH

Script Python en ligne de commande qui compte les échecs d'authentification SSH par adresse IP et signale celles qui dépassent un seuil.

## Prérequis
- Python 3.9 ou supérieur
- Aucune bibliothèque externe

## Utilisation
Depuis ce dossier :

```bash
python3 analyzer.py sample_auth.log
python3 analyzer.py sample_auth.log --threshold 3
```

## Exemple de résultat
Le fichier de démonstration contient plusieurs échecs provenant de `203.0.113.10`. Avec le seuil par défaut de 5, cette adresse est signalée.

## Fonctionnement
Le script recherche des motifs courants de journaux `sshd`, extrait les adresses IP et calcule le nombre d'échecs par adresse.

## Limites et sécurité
- Les formats de logs varient selon les distributions et les versions de SSH.
- Une adresse signalée n'est pas automatiquement malveillante : il faut vérifier le contexte.
- Les adresses de l'exemple appartiennent aux plages réservées à la documentation.
- Utilisez cet outil uniquement sur des journaux que vous êtes autorisé à analyser.

## Améliorations possibles
Ajouter l'export CSV/JSON, la prise en charge d'autres formats de logs, des tests unitaires et une visualisation des résultats.
