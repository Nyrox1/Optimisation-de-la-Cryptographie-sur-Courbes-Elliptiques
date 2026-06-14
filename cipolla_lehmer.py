import random



def symbole_legendre(a, p):
    if a % p == 0:
        return 0
    ls = pow(a, (p - 1) // 2, p)
    return -1 if ls == p - 1 else ls



def mul_ext(A, B, w2, p):
    u1, v1 = A
    u2, v2 = B
    u3 = (u1 * u2 + v1 * v2 * w2) % p
    v3 = (u1 * v2 + u2 * v1) % p
    return (u3, v3)



def pow_ext(base, exponent, w2, p):    
    result = (1, 0)
    while exponent > 0:
        if exponent % 2 == 1:
            result = mul_ext(result, base, w2, p)
        base = mul_ext(base, base, w2, p)
        exponent //= 2
    return result



def cipolla_lehmer(z, p):
    if symbole_legendre(z, p) != 1:
        raise ValueError("z n'est pas un résidu quadratique mod p")

    # On cherche un 'a' tel que a^2 - z ne soit pas un carré mod p
    while True:
        a = random.randint(0, p - 1)
        w2 = (a * a - z) % p
        if symbole_legendre(w2, p) == -1:
            break

    y_ext = pow_ext((a, 1), (p + 1) // 2, w2, p)

    return y_ext[0]



p = 1000000007 
z = 42          
carre = (z * z) % p
    
racine = cipolla_lehmer(carre, p)
print(f"La racine trouvée de {carre} mod {p} est : {racine}")
print(f"Vérification ({racine}^2 mod {p}) = {pow(racine, 2, p)}")