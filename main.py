import sys
import random
from cipolla_lehmer import cipolla_lehmer
from tonelli_shanks import tonelli_shanks

# Paramètres officiels de la courbe secp256k1
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
A = 0
B = 7
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

def inverse_mod(k, p):
    return pow(k, p - 2, p)

def add_points(P1, P2):
    if P1 is None: return P2
    if P2 is None: return P1
    x1, y1 = P1
    x2, y2 = P2
    
    if x1 == x2 and y1 != y2: return None
    
    if x1 == x2:
        if y1 == 0: return None
        num = (3 * x1 * x1 + A) % P
        denom = (2 * y1) % P
    else:
        num = (y2 - y1) % P
        denom = (x2 - x1) % P
        
    if denom % P == 0: return None
    
    m = (num * inverse_mod(denom, P)) % P
    x3 = (m * m - x1 - x2) % P
    y3 = (m * (x1 - x3) - y1) % P
    return (x3, y3)

def double_and_add(k, point):
    result = None
    current = point
    while k > 0:
        if k % 2 == 1:
            result = add_points(result, current)
        current = add_points(current, current)
        k //= 2
    return result

def compresser_cle(point):
    if point is None: return (0, 0)
    x, y = point
    return (x, y % 2)

def decompresser_cle(x, bit_parite, methode="tonelli"):
    y2 = (pow(x, 3, P) + A * x + B) % P
    
    # Sécurité double : si la méthode choisie échoue, on bascule sur l'autre
    try:
        if methode == "tonelli":
            y = tonelli_shanks(y2, P)
        else:
            y = cipolla_lehmer(y2, P)
    except ValueError:
        # Bascule de secours si l'un des algos tique sur un cas aux limites
        if methode == "tonelli":
            y = cipolla_lehmer(y2, P)
        else:
            y = tonelli_shanks(y2, P)
        
    if y % 2 != bit_parite:
        y = P - y
        
    return (x, y)

if __name__ == "__main__":
    print("--- Début de la simulation d'échange ECC (ECDH) ---\n")

    # Tirage de clés privées sur l'ordre de la courbe
    cle_privee_alice = random.randint(1, P - 1)
    cle_privee_bob = random.randint(1, P - 1)

    cle_publique_alice_complete = double_and_add(cle_privee_alice, (Gx, Gy))
    cle_publique_bob_complete = double_and_add(cle_privee_bob, (Gx, Gy))

    payload_sans_opti = f"{cle_publique_alice_complete[0]},{cle_publique_alice_complete[1]}"
    taille_sans_opti = len(payload_sans_opti.encode('utf-8'))
    
    cle_opti = compresser_cle(cle_publique_alice_complete)
    payload_avec_opti = f"{cle_opti[0]},{cle_opti[1]}"
    taille_avec_opti = len(payload_avec_opti.encode('utf-8'))

    print(f"Poids du message NON optimisé (x, y) : {taille_sans_opti} octets")
    print(f"Poids du message OPTIMISÉ (x, parité) : {taille_avec_opti} octets")
    gain = ((taille_sans_opti - taille_avec_opti) / taille_sans_opti) * 100
    print(f"-> Gain de bande passante réel : {gain:.2f}%\n")

    alice_envoie = compresser_cle(cle_publique_alice_complete)
    bob_envoie = compresser_cle(cle_publique_bob_complete)

    print(f"[Réseau] Alice envoie sa clé compressée : {alice_envoie}")
    print(f"[Réseau] Bob envoie sa clé compressée   : {bob_envoie}\n")

    cle_pub_bob_recuperee = decompresser_cle(bob_envoie[0], bob_envoie[1], methode="tonelli")
    cle_pub_alice_recuperee = decompresser_cle(alice_envoie[0], alice_envoie[1], methode="cipolla")

    print(f"[Calcul] Alice a reconstruit la clé de Bob : {cle_pub_bob_recuperee}")
    print(f"[Calcul] Bob a reconstruit la clé d'Alice   : {cle_pub_alice_recuperee}\n")

    secret_alice = double_and_add(cle_privee_alice, cle_pub_bob_recuperee)
    secret_bob = double_and_add(cle_privee_bob, cle_pub_alice_recuperee)

    print(f"Secret partagé calculé par Alice : {secret_alice}")
    print(f"Secret partagé calculé par Bob   : {secret_bob}")

    assert secret_alice == secret_bob
    print("\n Succès ! L'échange secp256k1 s'est déroulé sans aucune erreur.")