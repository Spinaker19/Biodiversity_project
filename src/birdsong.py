"""Fonctions communes du projet Bird song identification (Team 2).

Utilisation dans un notebook (dossier notebooks/) :
    import sys; sys.path.append("../src")
    from birdsong import *
"""
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import stft

# Dossier racine du projet (le dossier qui contient src/)
ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "audio"
FIGURES = ROOT / "figures"

# Fichier attribue a l'equipe
WAV_ASSIGNE = AUDIO / "pinson2.wav"

# Parametres choisis en W3C : fenetre de Hann de 23.2 ms, recouvrement 75 %
DUREE_FENETRE = 256 / 11025
RECOUVREMENT = 0.75


def lire_wav(chemin, verbose=True):
    """Lit un WAV et renvoie (fs, amplitude) avec amplitude en float entre -1 et 1.

    - Normalisation par la pleine echelle du format (pas par le max du signal),
      pour garder le vrai niveau de l'enregistrement (W3A).
    - 8 bits : non signe, zero a 128 -> (s - 128) / 128.
    - Stereo -> mono : moyenne (L + R) / 2 (decision de W1B).
    """
    chemin = Path(chemin)
    fs, data = wavfile.read(chemin)
    nb_canaux = 1 if data.ndim == 1 else data.shape[1]

    if data.dtype == np.uint8:
        amplitude = (data.astype(float) - 128) / 128
    elif data.dtype == np.int16:
        amplitude = data.astype(float) / 32768
    elif data.dtype == np.int32:
        amplitude = data.astype(float) / 2**31
    else:  # float32 / float64 : deja entre -1 et 1
        amplitude = data.astype(float)

    if amplitude.ndim > 1:
        amplitude = amplitude.mean(axis=1)

    if verbose:
        print("Fichier :", chemin.name)
        print("Fs      :", fs, "Hz (Nyquist =", fs / 2, "Hz)")
        print("Type    :", data.dtype)
        print("Canaux  :", nb_canaux)
        print("Frames  :", data.shape[0])
        print("Duree   :", round(data.shape[0] / fs, 2), "s")
        if fs != 44100 or data.dtype != np.int16:
            print("ATTENTION : le fichier n'est pas au format prevu (44100 Hz, 16 bits)")
    return fs, amplitude


def temps(signal, fs):
    """Axe du temps en secondes : t = n / fs."""
    return np.arange(len(signal)) / fs


def en_db(a):
    """Amplitude lineaire -> dB (dBFS si a est en pleine echelle)."""
    return 20 * np.log10(np.maximum(a, 1e-12))


def fenetre(nom, n):
    if nom == "rectangular":
        return np.ones(n)
    elif nom == "hamming":
        return np.hamming(n)
    elif nom == "blackman":
        return np.blackman(n)
    else:
        return np.hanning(n)


def spectrum(morceau, fs, nom_fenetre="hann", nfft=0):
    """Spectre d'amplitude de 0 a Nyquist (W3B).

    Corrige par 2 / somme(w) : un sinus pleine echelle donne 0 dBFS.
    """
    n = len(morceau)
    w = fenetre(nom_fenetre, n)
    if nfft == 0:
        nfft = n
    X = np.fft.rfft(morceau * w, nfft)
    amp = 2 * np.abs(X) / np.sum(w)
    f = np.fft.rfftfreq(nfft, 1 / fs)
    return f, amp


def spectro_db(signal, fs, duree_fenetre=DUREE_FENETRE, recouvrement=RECOUVREMENT,
               fenetre="hann"):
    """Spectrogramme en dBFS (W3C). Renvoie t, f, S, nperseg, noverlap.

    La longueur de fenetre est donnee en secondes pour avoir la meme resolution
    a 11025 Hz et a 44100 Hz.
    """
    nperseg = int(round(duree_fenetre * fs))
    noverlap = int(round(recouvrement * nperseg))
    f, t, Z = stft(signal, fs=fs, window=fenetre, nperseg=nperseg, noverlap=noverlap,
                   boundary=None, padded=False, scaling="spectrum")
    # scaling="spectrum" divise deja par la somme de la fenetre,
    # on multiplie par 2 pour le spectre d'un seul cote -> dBFS
    S = en_db(2 * np.abs(Z))
    return t, f, S, nperseg, noverlap


def affiche_spectro(t, f, S, titre, dynamique=60, decalage=0):
    """Affiche un spectrogramme avec seulement les `dynamique` dB sous le maximum."""
    import matplotlib.pyplot as plt
    haut = np.max(S)
    image = plt.pcolormesh(t + decalage, f / 1000, S, shading="auto", cmap="magma",
                           vmin=haut - dynamique, vmax=haut)
    plt.title(titre, fontsize=9.5)
    plt.ylabel("Frequency (kHz)")
    return image


def sauve(nom, dpi=200):
    """Sauvegarde la figure courante dans figures/."""
    import matplotlib.pyplot as plt
    FIGURES.mkdir(exist_ok=True)
    plt.savefig(FIGURES / nom, dpi=dpi)
