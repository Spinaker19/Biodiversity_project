# Biodiversity monitoring : détection et reconnaissance du chant du pinson

Équipe 2 : Baptiste Guilluy, Hugo Perdaens, Ibrahim Amghar
Cours 5EOBM50 Biodiversity Monitoring, ECAM, professeur François Defrance, 2026-2027

Le système prend un fichier WAV et dit s'il contient le chant de référence du pinson (`audio/pinson.wav`), et à quels instants. Il ne fait pas appel au deep learning : il prépare le signal, garde l'énergie entre 2 et 8 kHz, détecte les chants avec un seuil, puis compare le spectre moyen de chaque chant avec la référence.

## Structure

```
audio/        fichiers WAV (référence pinson.wav et fichiers de test)
notebooks/    notebook final, notebook de démonstration et notebooks des sessions
rapport/      rapport final (PDF et sources LaTeX)
Docx/         rapports des sessions W1 à W4 et présentation
src/          birdsong.py : fonctions communes des notebooks des sessions
```

Le notebook à lire en premier est `notebooks/Projet_biodiversity_ref_pinson.ipynb`. Il contient tout le projet avec `pinson.wav` comme référence : l'étude du chant, la détection, la comparaison, les tests sur les autres oiseaux, le filtrage, les tests de robustesse, les limites et le test du rythme. `notebooks/Demo_live.ipynb` est une version courte du système, utilisée pour la démonstration orale.

Les notebooks `W3A_time`, `W3B_fft`, `W3C_stft` et `W4A_detection` sont les notebooks de travail des premières sessions. Ils utilisent `pinson2.wav`, la référence de départ, et les fonctions de `src/birdsong.py`.

## Résultats principaux

| Fichier testé | Résultat |
|---|---|
| `pinson2.wav` (même scène, 11 025 Hz, 8 bits) | 2 chants sur 2, similarités 1,00 et 0,99 : match |
| `pinson_03.wav` (autre pinson) | 4 chants sur 4, similarités 0,47 à 0,77 : incertain |
| 13 fichiers de 11 autres espèces | aucune fausse correspondance, 7 rejetés, 6 incertains |

Avec le spectre seul, un autre pinson obtient les mêmes scores qu'une mésange bleue. En ajoutant le rythme et la durée du chant (partie 15 du notebook final), l'autre pinson (0,72) se sépare des autres espèces (0,29 au mieux).

## Installation

Avec [uv](https://docs.astral.sh/uv/) :

```bash
uv venv .venv
uv pip install --python .venv -r requirements.txt
```

Sans uv (Python 3.11 ou plus récent) :

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Lancer les notebooks

Ouvrir un `.ipynb` dans VS Code avec le kernel `.venv`, ou lancer JupyterLab avec `python -m jupyter lab`. Les notebooks se lancent depuis le dossier `notebooks/` et trouvent seuls les fichiers de `audio/`.
