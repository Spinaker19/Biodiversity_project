# CLAUDE.md — Bird song identification (Team 2)

Projet de cours BMM « Birdsong characteristics and signal analysis ».
Équipe 2 : Hugo Perdaens, Baptiste Guilluy, Ibrahim Amghar.
Analyse hors ligne de chants d'oiseaux en Python, avec des notebooks Jupyter.

## Fichier attribué
`audio/pinson2.wav` (copie de `Docx/pinson2.wav`, qu'il ne faut pas modifier) :
pinson des arbres, **11 025 Hz, 8 bits non signé, mono, 157 696 frames, 14,30 s**.
Il ne respecte pas le format nominal du cours (44,1 kHz, 16 bits).
- Deux chants : environ 2,8–4,9 s et 8,9–11,1 s. Environ 10 syllabes/s. Pic à −5 dBFS, pas d'écrêtage.
- Énergie entre ~2,2 et 5,5 kHz, pic principal ~3,7 kHz. Le chant est **coupé par la fréquence de Nyquist** (5 512,5 Hz).
- Les autres WAV de `audio/` (grive, merle, mésange, pic vert, pie, pigeon : 44,1 kHz, 16 bits, stéréo ; `mystère5.wav` : mono, 47 s)
  servent de références potentielles. Pour les comparer avec pinson2, il faut se limiter à 0–5,5 kHz.

## Choix déjà faits par l'équipe (à respecter)
| Étape | Choix |
|---|---|
| Stéréo → mono (W1B) | moyenne (L+R)/2 |
| Normalisation (W3A) | par la pleine échelle du format, pas par le max du signal. 8 bits : (s−128)/128 ; 16 bits : /32768 |
| FFT (W3B) | sur chaque chant séparément, fenêtre de Hann, NFFT = N, amplitude × 2/Σw → dBFS |
| STFT (W3C) | Hann **23,2 ms** (256 pts à 11 025 Hz, 1024 à 44,1 kHz), **75 % de recouvrement**, affichage avec 60 dB de dynamique, `scipy.signal.stft(scaling="spectrum")` × 2 |

Ces paramètres sont dans `src/birdsong.py` (`DUREE_FENETRE`, `RECOUVREMENT`). Ne pas les redéfinir dans les notebooks.

## Structure
```
audio/       WAV (originaux non modifiés)
Docx/        énoncés et rapports W1B..W4C (.docx, en anglais), présentation W2A (.pptx)
notebooks/   un notebook par livrable : W3A_time, W3B_fft, W3C_stft, W4A_detection...
src/         birdsong.py : lire_wav, temps, spectrum, en_db, spectro_db, affiche_spectro, sauve
figures/     PNG générés par les notebooks (sauve("nom.png")), à coller dans les docx
```
Les notebooks se lancent depuis `notebooks/` et commencent par :
```python
import sys; sys.path.append("../src")
from birdsong import *
```

## Environnement
```bash
uv venv .venv && uv pip install --python .venv -r requirements.txt
.venv/bin/python -m jupyter lab        # ou ouvrir les .ipynb dans VS Code avec le kernel .venv
```
Pour vérifier qu'un notebook s'exécute :
`cd notebooks && ../.venv/bin/python -m nbconvert --to notebook --execute --inplace W3A_time.ipynb`

Toute nouvelle librairie va dans `requirements.txt`. Le dossier `.venv/` n'est pas versionné.

## Conventions
- Commentaires et noms de variables dans le code : **en français**, sans accents (style de l'équipe).
- Titres et axes des figures, texte des rapports docx : **en anglais**.
- Unités réelles sur les axes : temps en s (t = n/Fs), fréquence en Hz/kHz de 0 à Nyquist, amplitude en pleine échelle ou dBFS.
- Code simple et lisible pour des étudiants. Chaque choix de paramètre doit être **justifié** et illustré par un graphe comparatif, comme le demandent les énoncés.

## État d'avancement (au 2026-11-25)
- W1B, W1C, W2A, W2B, W3A, W3B et W3C sont faits (voir Docx/). Les notebooks W3 reprennent le code des annexes des docx.
- ⚠️ Les notebooks W3 **n'ont pas encore été exécutés** : sous Windows, Smart App Control bloquait scipy.signal.
  Première chose à faire sous Linux : les exécuter et vérifier qu'ils reproduisent les figures et chiffres des docx.
- Erreur connue dans W3A.docx : le texte dit « 76 % de zéros hors des chants ». C'est 76 % sur **tout** le fichier et 97 % hors des chants.
  Le notebook calcule les deux ; il reste à corriger le docx.
- **À faire, séance 4-5 :**
  - Prétraitement par **filtre passe-bande**, pas encore défini : type, ordre et fréquences de coupure à justifier. Une bande ~2–5,5 kHz est suggérée par W3B.
  - **W4A** : détection temporelle (pic / RMS / énergie à court terme), choix et limites du seuil de déclenchement. Le squelette est dans `notebooks/W4A_detection.ipynb`.
  - **W4B** : autocorrélation à plusieurs échelles (F0 sur le signal brut, modulations sur l'enveloppe d'amplitude, cadence des syllabes sur l'enveloppe d'énergie, répétitions de phrases), avec des paramètres justifiés.
  - **W4C** : détection dans le spectrogramme, influence de la taille FFT, du recouvrement et de la fenêtre sur la détection, paramètres justifiés.
- Objectif final : identification de l'espèce par comparaison avec des références. Rester prudent : « supports, not proof », comme dans W1C et W3C.
