# Attrition API — TechNova Partners

Mise en production du modèle de classification du projet 4, qui estime la probabilité qu'un employé de
TechNova Partners quitte l'entreprise. Projet réalisé pour Futurisys.

## Contenu du dépôt

```
.
├── data/raw/          # extraits RH du projet 4 (SIRH, évaluations, sondage)
├── notebooks/         # analyse exploratoire et modélisation du projet 4
├── models/            # modèles entraînés (générés, non versionnés)
├── docs/              # documentation du projet
├── requirements.txt       # bibliothèques nécessaires au projet
└── requirements-dev.txt   # bibliothèques + outils de développement (Jupyter)
```

## Installation

Prérequis : Python 3.12 ou plus récent, Git.

```bash
git clone https://github.com/malak123545/attrition-api.git
cd attrition-api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

`requirements.txt` seul suffit pour exécuter le projet. `requirements-dev.txt` ajoute JupyterLab pour ouvrir le
notebook :

```bash
jupyter lab notebooks/analyse_attrition.ipynb
```

## Contribuer

Les conventions de branches, de commits et de versions sont décrites dans
[docs/standards.md](docs/standards.md).
