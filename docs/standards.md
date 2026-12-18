# Conventions du projet

## Branches

| Branche | Rôle |
|---|---|
| `main` | Version stable ; chaque version livrée y est marquée d'un tag |
| `develop` | Intégration : reçoit les branches de travail terminées |
| `feature/<sujet>` | Une fonctionnalité ou une tâche, par exemple `feature/readme` |
| `fix/<sujet>` | Une correction de bug, par exemple `fix/missing-values` |

`<sujet>` est écrit en anglais, en minuscules, avec des tirets entre les mots.

Cycle de travail :

1. Créer la branche depuis `develop` : `git switch -c feature/<sujet> develop`.
2. Commiter sur cette branche.
3. La fusionner dans `develop` avec `git merge --no-ff`, pour garder la trace de la branche dans l'historique.
4. Quand `develop` est stable, la fusionner dans `main` et poser un tag.

## Messages de commit

Format : `type(scope): subject`, en anglais, au présent, sans point final, 72 caractères au plus.

| Type | Usage |
|---|---|
| `feat` | Nouvelle fonctionnalité |
| `fix` | Correction de bug |
| `docs` | Documentation |
| `test` | Ajout ou modification de tests |
| `refactor` | Réorganisation du code sans changement de comportement |
| `chore` | Mise en place, configuration, dépendances |

`scope` désigne la partie du projet concernée (`repo`, `readme`, `data`…).

Exemple : `docs(readme): add project overview and installation instructions`.

## Versions

Les versions suivent le format `vX.Y.Z` (versionnage sémantique) :

- `X` (majeure) : changement incompatible avec la version précédente ;
- `Y` (mineure) : ajout compatible ;
- `Z` (correctif) : correction de bug.

Une version est marquée par un tag annoté sur `main` :

```bash
git tag -a v0.1.0 -m "v0.1.0: repository foundation"
git push origin v0.1.0
```

## Conflits

En cas de conflit lors d'une fusion, le résoudre avec l'outil intégré de l'éditeur (dans VS Code : *Accept Current*,
*Accept Incoming* ou *Accept Both*), puis `git add` sur le fichier et `git commit` pour terminer la fusion.
