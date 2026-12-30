"""A-11u — Analyse : partage cœur / bord de l'écart TORAX-QLKNN / TRANSP-TGLF, témoin sans seuil.

Lit les `serie_u*.json` (calculs de `lancer.sh`) et la fig. 6(d) de Rodriguez-Fernandez et al. 2020
(doi:10.1017/S0022377820001075, p. 13), lue en vecteurs dans A-11e (`../a11e_piedestal/fig6d_courbes.json`).
Sortie : `analyse.txt` (python -I analyse.py > analyse.txt).

Méthode du partage cœur / bord (choix de l'agent, réversible) : T(ρ) = T(0,94) · exp(∫ρ^0,94 L dρ), avec
L = −d ln T/dρ. On recompose des profils hybrides : L de TORAX ou de TRANSP sur le cœur (ρ < 0,5) et
sur le bord du cœur (0,5 ≤ ρ ≤ 0,94), ancrés au même haut de piédestal (celui de TORAX ; l'écart au haut
publié est donné). Pfus est estimée par ∫ n_e² ⟨σv⟩(T_i) dV (Bosch-Hale 1992, coefficients copiés de
TORAX 2.0.0, `torax/_src/sources/fusion_heat_source.py` l. 97-123), n_e et dV/dρ de TORAX (densité
prescrite, identique dans tous les cas). La composition étant la même partout, seuls les rapports
servent. L'écart ln(Pfus TORAX/Pfus publié) est partagé entre les deux zones par la moyenne des deux
ordres de substitution (Shapley à deux facteurs).
"""
import json, os

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
FIG = json.load(open(os.path.join(ICI, '..', 'a11e_piedestal', 'fig6d_courbes.json')))
Q_PUB = {1.0: 9.047, 2 / 3: 5.093, 0.5: 3.063}  # fig. 6(c), lus en A-11c (`../a11w_sensibilite_piedestal/README.md`)
RT, RC = 0.94, 0.5
G = np.linspace(0, RT, 471)


def serie(nom):
    return json.load(open(os.path.join(ICI, f'serie_{nom}.json')))


def pub(f, esp):
    cas = {1.0: 'EPED', 2 / 3: '2/3', 0.5: '1/2'}[f]
    c = [c for c in FIG['cas'] if abs(c['T_ped_sur_EPED'] - f) < 1e-3 and c['espece'] == esp][0]
    r, T, e = map(np.array, (c['rho'], c['T_keV'], c['epaisseur']))
    ok = (e < 0.5) & (r <= RT + 1e-9)
    return np.interp(G, r[ok], T[ok]), cas


def prof(d, var, quoi='moyenne'):
    p = d['profils'][var]
    return np.array(p['rho']), np.array(p[quoi])


def sigv(T):
    mrc2, BG = 1124656, 34.3827
    C1, C2, C3, C4, C5, C6, C7 = 1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5
    th = T / (1 - T * (C2 + T * (C4 + T * C6)) / (1 + T * (C3 + T * (C5 + T * C7))))
    xi = (BG ** 2 / (4 * th)) ** (1 / 3)
    return C1 * th * np.sqrt(xi / (mrc2 * T ** 3)) * np.exp(-3 * xi) * 1e-6


def pfus(d, Ti_coeur):
    """Pfus relative : Ti_coeur sur G (ρ ≤ 0,94), TORAX au-delà."""
    r, ti = prof(d, 'T_i'); rn, ne = prof(d, 'n_e'); rv, vpr = prof(d, 'vpr')
    x = np.linspace(0, 1, 1001)
    T = np.where(x <= RT, np.interp(x, G, Ti_coeur), np.interp(x, r, ti))
    f = np.interp(x, rn, ne) ** 2 * sigv(T) * np.interp(x, rv, vpr)
    return float(np.trapezoid(f, x))


def L(T):
    return -np.gradient(np.log(T), G)


def recompose(Ttop, Lc, Lb):
    Lh = np.where(G < RC, Lc, Lb)
    I = np.concatenate([[0], np.cumsum(0.5 * (Lh[1:] + Lh[:-1]) * np.diff(G))])
    return Ttop * np.exp(I[-1] - I)


print('# A-11u — sorties de analyse.py (chiffres cités par README.md)\n')
print('## 1. Calculs TORAX (Q = Pfus/(P_ICRF + P_ohm), moyenne sur 8-14 s ; publié : fig. 6(c))')
CAS = [('u1_qlknn_f100', 'QLKNN', 1.0), ('u3_qlknn_f0667', 'QLKNN', 2 / 3), ('u2_qlknn_f050', 'QLKNN', 0.5),
       ('u4_sansetg_f100', 'QLKNN sans ETG', 1.0), ('u5_sansetg_f050', 'QLKNN sans ETG', 0.5),
       ('u10_qlknn_f100_sans_scie', 'QLKNN sans scie', 1.0), ('u11_qlknn_f050_sans_scie', 'QLKNN sans scie', 0.5),
       ('u6_bgb_f100', 'BgB ×1,2', 1.0), ('u7_bgb_f050', 'BgB ×1,2', 0.5),
       ('u8_bgb_f100_sans_scie', 'BgB ×1,2 sans scie', 1.0), ('u9_bgb_f050_sans_scie', 'BgB ×1,2 sans scie', 0.5),
       ('u12_tglfnn_f100', 'TGLFNN-UKAEA', 1.0), ('u13_tglfnn_f050', 'TGLFNN-UKAEA', 0.5)]
D = {n: serie(n) for n, _, _ in CAS}
for n, m, f in CAS:
    d = D[n]
    print(f'- {n:26s} {m:20s} T_ped/EPED {f:.3f} : Q {d["Q_moy"]:.15g}  Pfus {d["Pfus_MW_moy"]:.2f} MW  '
          f'Te0 {d["Te0_keV_moy"]:.2f} keV  ρ(q=1) {d.get("rho_q1_moy")}  crashs {d["n_crash_fenetre"]}')
print('\n## 2. Rapport Q(1/2)/Q(EPED) (publié %.4f)' % (Q_PUB[0.5] / Q_PUB[1.0]))
for a, b, m in [('u1_qlknn_f100', 'u2_qlknn_f050', 'QLKNN (référence, = d1/d2 de A-11d)'),
                ('u4_sansetg_f100', 'u5_sansetg_f050', 'QLKNN sans ETG'),
                ('u10_qlknn_f100_sans_scie', 'u11_qlknn_f050_sans_scie', 'QLKNN sans dents de scie'),
                ('u6_bgb_f100', 'u7_bgb_f050', 'Bohm-gyroBohm ×1,2 (témoin sans seuil)'),
                ('u8_bgb_f100_sans_scie', 'u9_bgb_f050_sans_scie', 'Bohm-gyroBohm ×1,2 sans dents de scie'),
                ('u12_tglfnn_f100', 'u13_tglfnn_f050', 'TGLFNN-UKAEA multimachine (substitut de TGLF)')]:
    qa, qb = D[a]['Q_moy'], D[b]['Q_moy']
    print(f'- {m:42s} : {qa:.3f} → {qb:.3f}, rapport {qb / qa:.4f}')

print('\n## 3. Profils TORAX (modèle du nom du calcul, moyenne 8-14 s) contre TRANSP-TGLF (fig. 6(d)), en keV')
for n, f in (('u1_qlknn_f100', 1.0), ('u3_qlknn_f0667', 2 / 3), ('u2_qlknn_f050', 0.5),
             ('u12_tglfnn_f100', 1.0), ('u13_tglfnn_f050', 0.5), ('u6_bgb_f100', 1.0), ('u7_bgb_f050', 0.5)):
    d = D[n]
    print(f'{n} :')
    for esp, var in (('Te', 'T_e'), ('Ti', 'T_i')):
        Tp, cas = pub(f, esp); r, T = prof(d, var); Tt = np.interp(G, r, T)
        pts = ' | '.join(f'{x:.2f}: {np.interp(x, G, Tp):5.2f}/{np.interp(x, G, Tt):5.2f}' for x in (0, .2, .4, .5, .7, .94))
        lc = [np.mean(L(X)[(G > 0.15) & (G < RC)]) for X in (Tp, Tt)]
        lb = [np.mean(L(X)[(G >= RC) & (G <= RT)]) for X in (Tp, Tt)]
        print(f'- {cas:4s} {esp} publié/TORAX  {pts}  ; −dlnT/dρ moyen 0,15-0,5 : {lc[0]:.3f}/{lc[1]:.3f} ;'
              f' 0,5-0,94 : {lb[0]:.3f}/{lb[1]:.3f}')

print('\n## 4. Partage cœur (ρ < 0,5) / bord du cœur (0,5-0,94) de ln(Pfus TORAX / Pfus publié), profils T_i')
print('Contrôle du substitut : Pfus(substitut, profils TORAX) relative au cas EPED, contre Pfus TORAX :')
P0 = pfus(D['u1_qlknn_f100'], np.interp(G, *prof(D['u1_qlknn_f100'], 'T_i')))
for n, f in (('u1_qlknn_f100', 1.0), ('u3_qlknn_f0667', 2 / 3), ('u2_qlknn_f050', 0.5)):
    d = D[n]
    s = pfus(d, np.interp(G, *prof(d, 'T_i'))) / P0
    print(f'- {n:16s} substitut {s:.4f} ; TORAX {d["Pfus_MW_moy"] / D["u1_qlknn_f100"]["Pfus_MW_moy"]:.4f}')
PART = {}
for n, f in (('u1_qlknn_f100', 1.0), ('u3_qlknn_f0667', 2 / 3), ('u2_qlknn_f050', 0.5)):
    d = D[n]
    Tp, cas = pub(f, 'Ti'); r, T = prof(d, 'T_i'); Tt = np.interp(G, r, T)
    top = Tt[-1]
    Lp, Lt = L(Tp), L(Tt)
    F = {(c, b): np.log(pfus(d, recompose(top, Lc, Lb)))
         for c, Lc in (('T', Lt), ('P', Lp)) for b, Lb in (('T', Lt), ('P', Lp))}
    total = F['T', 'T'] - F['P', 'P']
    coeur = 0.5 * ((F['T', 'T'] - F['P', 'T']) + (F['T', 'P'] - F['P', 'P']))
    bord = 0.5 * ((F['T', 'T'] - F['T', 'P']) + (F['P', 'T'] - F['P', 'P']))
    lt = np.log(pfus(d, Tt) / pfus(d, Tp))
    PART[f] = (total, coeur, bord)
    print(f'- {cas:4s} : T_i(0,94) TORAX {top:.3f} / publié {Tp[-1]:.3f} keV ; ln(Pfus T/P) à haut égal {total:+.4f} '
          f'(avec les hauts propres {lt:+.4f}) = cœur {coeur:+.4f} + bord {bord:+.4f}'
          f' ; Pfus T/P {np.exp(total):.3f}, part du cœur {100 * coeur / total:.0f} %')
t1, c1, b1 = PART[1.0]; t2, c2, b2 = PART[0.5]
dt_, dc, db = t2 - t1, c2 - c1, b2 - b1
print(f'\nEffet sur ln[rapport (1/2)/(EPED)] : {dt_:+.4f} (rapport des Pfus ×{np.exp(dt_):.3f}) = cœur {dc:+.4f}'
      f' ({100 * dc / dt_:.0f} %) + bord {db:+.4f} ({100 * db / dt_:.0f} %)')

print('\n## 5. Dents de scie : rayon de q = 1 et q sur l\'axe (moyennes 8-14 s)')
for n in ('u1_qlknn_f100', 'u2_qlknn_f050', 'u10_qlknn_f100_sans_scie', 'u11_qlknn_f050_sans_scie',
          'u6_bgb_f100', 'u7_bgb_f050', 'u12_tglfnn_f100', 'u13_tglfnn_f050'):
    d = D[n]; r, q = prof(d, 'q')
    print(f'- {n:26s} ρ(q=1) {d.get("rho_q1_moy")}  q0 {d.get("q0_moy"):.3f}  inversion médiane '
          f'{d.get("rayon_inversion_median")}  période médiane {d.get("periode_mediane_s")} s')

print('\n## 6. chi turbulent ionique moyen (m²/s) : cœur ρ 0,2-0,5, bord du cœur ρ 0,5-0,94')
for n in ('u1_qlknn_f100', 'u2_qlknn_f050', 'u6_bgb_f100', 'u7_bgb_f050', 'u12_tglfnn_f100', 'u13_tglfnn_f050'):
    r, c = prof(D[n], 'chi_turb_i'); m = (r > 0.2) & (r < 0.5)
    r2, c2 = prof(D[n], 'chi_turb_i'); mb = (r2 >= 0.5) & (r2 < 0.94)
    print(f'- {n:16s} cœur {np.mean(c[m]):.3f}  bord du cœur {np.mean(c2[mb]):.3f}')
