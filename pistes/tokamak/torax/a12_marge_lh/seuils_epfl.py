"""A-12 — Reproduction des éq. (10) et (11) de De Lucca et al., arXiv 2605.00624v3 (source TeX,
l. 179 et 183) : densité minimale n_min et puissance minimale P_min du seuil L–H.
Constantes publiées : K_n = 1,21, K_P = 0,0213 ; Lambda = 15 (légende fig. 4) ; Zeff 1,5, M 2,5.
R et a ne sont pas donnés dans l'article : valeurs prises dans les fiches du dépôt
(ITER R 6,2 m, a 2,0 m ; SPARC R 1,85 m, a 0,57 m, Creely 2020 tableau 1).
Publié : ITER n_min 5,8e19, P_min 43 MW ; SPARC n_min 2,6e20, P_min 26 MW.
"""
import json
# CODATA 2018 (https://physics.nist.gov/cuu/Constants/), sans dépendance externe.
e0, me, e, mu0 = 8.8541878128e-12, 9.1093837015e-31, 1.602176634e-19, 1.25663706212e-6
m_p = 1.67262192369e-27
mh = 1.66053906660e-27 * 1.00782503207  # masse de l'atome d'hydrogène (u × 1,00782503207)
# Variante : masse du proton (l'article écrit m_h sans préciser) -> écart < 0,1 %, imprimé plus bas.
KN, KP, LAMBDA = 1.21, 0.0213, 15.0


def n_min(Ip, B, a, Zeff=1.5, M=2.5, mh=mh):
    return KN * e0**(2/3) * me**(2/3) / (e**(4/3) * mu0**(1/3) * LAMBDA**(1/3) * mh**(2/3)) \
        * Ip**(1/3) * B / (Zeff**(1/3) * a**(2/3) * M**(2/3))


def p_min(Ip, B, a, R, Zeff=1.5, M=2.5, mh=mh):
    return KP * e**0.5 * LAMBDA**0.25 * me / (e0**0.5 * mh**1.25 * mu0) \
        * a**0.5 * R * B**1.75 * Ip**0.25 * Zeff**0.25 / M**1.25


MACHINES = {'ITER': dict(Ip=15e6, B=5.3, a=2.0, R=6.2, n_pub=5.8e19, P_pub=43.0),
            'SPARC': dict(Ip=8.7e6, B=12.2, a=0.57, R=1.85, n_pub=2.6e20, P_pub=26.0)}

if __name__ == '__main__':
    out = {}
    for nom, m in MACHINES.items():
        n = n_min(m['Ip'], m['B'], m['a']); P = p_min(m['Ip'], m['B'], m['a'], m['R']) / 1e6
        out[nom] = {'n_min_m3': n, 'n_pub': m['n_pub'], 'ecart_n_pc': 100 * (n / m['n_pub'] - 1),
                    'P_min_MW': P, 'P_pub': m['P_pub'], 'ecart_P_pc': 100 * (P / m['P_pub'] - 1),
                    'P_min_MW_mh_proton': p_min(m['Ip'], m['B'], m['a'], m['R'], mh=m_p) / 1e6}
    # Sensibilité SPARC : Zeff, M (DT 50/50 -> 2,5), a.
    s = MACHINES['SPARC']
    out['SPARC_sensibilite'] = {f'Zeff={z}': p_min(s['Ip'], s['B'], s['a'], s['R'], Zeff=z) / 1e6 for z in (1.2, 1.5, 2.0)}
    out['SPARC_sensibilite'] |= {f'M={M}': p_min(s['Ip'], s['B'], s['a'], s['R'], M=M) / 1e6 for M in (2.0, 2.5)}
    print(json.dumps(out, indent=1))
    json.dump(out, open(__file__.replace('.py', '.json'), 'w'), indent=1)
