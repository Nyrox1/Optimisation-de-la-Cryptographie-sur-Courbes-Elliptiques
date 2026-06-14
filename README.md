# Optimisation de la Cryptographie sur Courbes Elliptiques (ECC)

Ce dépôt rassemble les implémentations réalisées dans le cadre de mon **TIPE** (Travail d'Initiative Personnelle Encadré) portant sur l'optimisation des ressources mémoires en cryptographie sur courbes elliptiques (ECC) via la résolution d'équations quadratiques modulaires.

---

## 🔬 Problématique et Objectifs du TIPE

> **Problématique :** Dans quelle mesure la résolution d'équations quadratiques modulaires permet-elle d'optimiser la cryptographie sur courbes elliptiques ?

Le projet s'articule autour de trois axes majeurs :
1. **Compréhension et implémentation du cœur ECC** (arithmétique sur corps finis, addition de points, double-and-add).
2. **Développement d'algorithmes de calcul de racine carrée modulaire** (Tonelli-Shanks et Cipolla-Lehmer) appliqués à la décompression de points.
3. **Simulation d'un protocole d'échange de clés (ECDH)** pour quantifier le compromis entre le gain de stockage réseau et le coût de calcul.

---

## 🛠️ Architecture du Code & Algorithmes Étudiés

Le projet est modulaire, dissociant la gestion de la courbe de l'implémentation des solveurs quadratiques :

### 1. Cœur ECC & Simulation (`main.py`)
* **Arithmétique sur courbe :** Implémentation des lois de groupe sur les courbes de Weierstrass définies sur un corps fini $\mathbb{F}_p$ (gestion de l'inversion modulaire, des cas d'annulation et du point à l'infini).
* **Exponentiation et multiplication scalaire :** Utilisation de l'algorithme *Double-and-Add* pour calculer efficacement les clés publiques à partir des clés privées.
* **Compression & Décompression :** Technique consistant à ne stocker/transmettre que l'abscisse $x$ et un bit de parité pour l'ordonnée $y$. L'équation $y^2 = x^3 + ax + b \pmod p$ est ensuite résolue pour reconstruire le point.
* **Mesure de performance :** Évaluation en temps réel du gain d'espace mémoire (en octets transmis) généré par l'optimisation.

### 2. Algorithme de Tonelli-Shanks (`tonelli_shanks.py`)
* **Principe :** Cet algorithme permet de résoudre l'équation $y^2 \equiv z \pmod p$. Il s'appuie sur la décomposition de l'ordre du groupe multiplicatif $p - 1 = Q \cdot 2^S$. 
* **Spécificité :** Si $S = 1$ (cas où $p \equiv 3 \pmod 4$), l'algorithme utilise un raccourci direct via le critère d'Euler. Si $S > 1$ ($p \equiv 1 \pmod 4$), il utilise une méthode de descente de sous-groupes en cherchant l'ordre d'un non-résidu quadratique.

### 3. Algorithme de Cipolla-Lehmer (`cipolla_lehmer.py`)
* **Principe :** Également dédié à l'extraction de racines carrées modulaires, cet algorithme adopte une approche radicalement différente de Tonelli-Shanks. Elle consiste à trouver un entier $a$ tel que $\omega^2 = a^2 - z$ soit un non-résidu quadratique mod $p$.
* **Extension de corps :** Le calcul de la racine s'effectue en construisant un corps d'extension quadratique $\mathbb{F}_p[\omega]$ (analogue aux nombres complexes) et en y réalisant une exponentiation rapide d'un élément étendu : $(a + \omega)^{\frac{p+1}{2}}$.

---

## 🚀 Utilisation et Tests

### Prérequis
Avoir Python 3 installé avec sa bibliothèque standard (`sys`, `random`).

### Lancement des simulations
Le fichier `main.py` fait office de point d'entrée global. Il charge la courbe standardisée (ex: `secp256k1`), génère un échange Diffie-Hellman (ECDH) complet entre Alice et Bob, compresse les paquets, mesure le gain de bande passante et orchestre la décompression via les modules importés.

```bash
python3 main.py
```
