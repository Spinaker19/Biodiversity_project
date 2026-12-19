# Biodiversity monitoring : détection et reconnaissance du chant du pinson

Le système prend un fichier WAV et dit s'il contient le chant de référence du pinson (`audio/pinson.wav`), et à quels instants.

## Structure

```
audio/        fichiers WAV (référence et fichiers de test)
notebooks/    notebook final, démonstration et notebooks des sessions
rapport/      rapport final (PDF et sources LaTeX)
Docx/         rapports des sessions et présentation
src/          fonctions communes des notebooks des sessions
```

Le notebook principal est `notebooks/Projet_biodiversity_ref_pinson.ipynb`. `Demo_live.ipynb` est une version courte du système utilisée pour la démonstration.

## Lancer les notebooks

```bash
pip install -r requirements.txt
```

Les notebooks se lancent depuis le dossier `notebooks/` et trouvent seuls les fichiers de `audio/`.
