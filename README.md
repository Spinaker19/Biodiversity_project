# Bird song identification — Team 2

Perdaens Hugo, Guilluy Baptiste, Amghar Ibrahim

Analyse du chant d'oiseau en Python (Jupyter notebooks). Fichier attribué : `audio/pinson2.wav`
(11 025 Hz, 8 bits, mono, 14,3 s).

## Structure

```
audio/        fichiers WAV (ne pas modifier les originaux)
Docx/         rapports W1x..W4x et présentation
notebooks/    un notebook par travail (W3A_time, W3B_fft, W3C_stft, W4A_detection, ...)
src/          birdsong.py : fonctions communes (lecture WAV, FFT, spectrogramme, ...)
figures/      figures générées par les notebooks (à coller dans les docx)
```

Les notebooks importent les fonctions communes avec :

```python
import sys; sys.path.append("../src")
from birdsong import *
```

Les paramètres choisis (fenêtre de Hann 23,2 ms, recouvrement 75 %, voir W3C) sont définis
une seule fois dans `src/birdsong.py`.

## Installation (une seule fois)

Avec [uv](https://docs.astral.sh/uv/) :

```bash
uv venv .venv
uv pip install --python .venv -r requirements.txt
```

Sans uv (Python ≥ 3.11 installé) :

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Lancer les notebooks

- **VS Code** : ouvrir un `.ipynb`, choisir le kernel `.venv` en haut à droite.
- **JupyterLab** : `.venv\Scripts\python -m jupyter lab` (Windows) ou `.venv/bin/python -m jupyter lab`.

Les notebooks se lancent depuis le dossier `notebooks/` (chemins relatifs).

## Règles de collaboration

- Ne pas commiter `.venv/` (déjà dans `.gitignore`).
- Ajouter toute nouvelle librairie dans `requirements.txt`.
- Avant de commiter un notebook, faire *Restart & Run All* pour que les sorties soient à jour.
