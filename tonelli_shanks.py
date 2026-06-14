import random



def symbole_legendre(a, p):
    if a % p == 0:
        return 0
    ls = pow(a, (p - 1) // 2, p)
    return -1 if ls == p - 1 else ls



def tonelli_shanks(z, p):
    if symbole_legendre(z, p) != 1:
        raise ValueError()

    Q = p - 1
    S = 0
    while Q % 2 == 0:
        Q //= 2
        S += 1

    if S == 1:
        return pow(z, (p + 1) // 4, p)

    n = 2
    while symbole_legendre(n, p) != -1:
        n += 1

    c = pow(n, Q, p)
    t = pow(z, Q, p)
    R = pow(z, (Q + 1) // 2, p)
    M = S

    while t != 1:
        t_prime = t
        i = 0
        for i in range(1, M):
            t_prime = (t_prime * t_prime) % p
            if t_prime == 1:
                break
        
        b = pow(c, 1 << (M - i - 1), p)
        
        R = (R * b) % p
        c = (b * b) % p
        t = (t * c) % p
        M = i

    return R
    
    
p = 1000000007  # p = 3 mod 4
p2 = 1000000009 # p2 = 1 mod 4
    
z = 5
carre = (z * z) % p2
    
racine = tonelli_shanks(carre, p2)
print(f"Racine de {carre} mod {p2} = {racine}")
print(f"Vérification : ({racine}^2) mod {p2} = {pow(racine, 2, p2)}")