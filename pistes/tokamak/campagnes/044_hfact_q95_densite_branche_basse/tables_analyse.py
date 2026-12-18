"""044 — tableaux de analyse.md, depuis resultats.csv (python3 -I tables_analyse.py).
Comparaisons : 043 (contrôles au bit près) et 037 (branche Pinj 200 MW, l_hf*)."""
import csv, glob, os
ICI = os.path.dirname(os.path.abspath(__file__))
lit = lambda p: {r['nom']: r for r in csv.DictReader(open(p))}
R = lit(os.path.join(ICI, 'resultats.csv'))
R43 = lit(glob.glob(os.path.join(ICI, '..', '043_*', 'resultats.csv'))[0])
R37 = lit(glob.glob(os.path.join(ICI, '..', '037_*', 'resultats.csv'))[0])
g = lambda r, k: float(r[k])
f = lambda x, n: f'{x:.{n}f}'.replace('.', ',')
pc = lambda a, b: f'{100*(a/b-1):+.2f} %'.replace('.', ',')
R0, C, P = 'R0_m', 'coe_mUSD_kWh_1990', 'Pinj_MW'
# 0. contrôles
for nom, O in (('043', R43), ('037', R37)):
    com = sorted(set(R) & set(O))
    d = [n for n in com if R[n][R0] != O[n][R0] or R[n][C] != O[n][C]]
    print(f'Contrôle {nom} : {len(com)} communes, {len(d)} différentes : {d}')
print(f"faisables : {sum(r['faisable'] == 'True' for r in R.values())}/{len(R)}")
ref, ref_h = R['ref'], R['ref_h']
# 1. hfact : m_c (montante), l_c (descendante), h_c (Pinj 200)
print('\n| H | `m_c` R0 (m) | `m_c` coût | `m_c` Pinj | `l_c` ΔR0 / Δcoût vs `m_c` | `h_c` coût (Pinj 200) | Δcoût `m_c`/`h_c` | `m_c` ΔR0 / Δcoût vs `ref` |\n|---|---|---|---|---|---|---|---|')
ecl = []
for h in range(86, 121):
    m = R[f'm_c{h:03d}']; l = R.get(f'l_c{h:03d}'); hh = R.get(f'h_c{h:03d}')
    s_l = f'{pc(g(l,R0),g(m,R0))} / {pc(g(l,C),g(m,C))}' if l else '–'
    if l: ecl.append((abs(g(l,R0)/g(m,R0)-1), abs(g(l,C)/g(m,C)-1)))
    s_h = f"{f(g(hh,C),2)} | {pc(g(m,C),g(hh,C))}" if hh else '– | –'
    if h % 2 == 0 or h == 120:
        print(f"| {f(g(m,'H'),2)} | {f(g(m,R0),5)} | {f(g(m,C),2)} | {f(g(m,P),2)} | {s_l} | {s_h} | {pc(g(m,R0),g(ref,R0))} / {pc(g(m,C),g(ref,C))} |")
print(f'l_c vs m_c : écart max R0 {100*max(e[0] for e in ecl):.3f} %, coût {100*max(e[1] for e in ecl):.3f} %')
pin = [g(R[f'm_c{h:03d}'], P) for h in range(86, 121)]
print(f'Pinj m_c086..m_c120 : {min(pin):.2f} à {max(pin):.2f} MW')
print(f"m_c120 vs ref : R0 {pc(g(R['m_c120'],R0),g(ref,R0))}, coût {pc(g(R['m_c120'],C),g(ref,C))} ; vs 037 l_b15 : R0 {pc(g(R['m_c120'],R0),g(R37['l_b15'],R0))}, coût {pc(g(R['m_c120'],C),g(R37['l_b15'],C))}")
# 2. densité et q95
def echelle(pref, cles, O37):
    print(f'\n| config | R0 (m) | coût | Pinj (MW) | nₑ (10²⁰ m⁻³) | ΔR0 / Δcoût vs `ref` | ΔR0 / Δcoût vs `ref_h` |\n|---|---|---|---|---|---|---|')
    for k in cles:
        r = R[pref + k]
        print(f"| `{pref+k}` | {f(g(r,R0),5)} | {f(g(r,C),2)} | {f(g(r,P),2)} | {f(g(r,'ne_m3')/1e20,3)} | {pc(g(r,R0),g(ref,R0))} / {pc(g(r,C),g(ref,C))} | {pc(g(r,R0),g(ref_h,R0))} / {pc(g(r,C),g(ref_h,C))} |")
    for a, b in O37:
        print(f"  {a} (044) vs {b} (037) : R0 {pc(g(R[a],R0),g(R37[b],R0))}, coût {pc(g(R[a],C),g(R37[b],C))}")
echelle('l_dn', ['1_05','1_10','1_15','1_20','1_25','1_30','1_40','1_60','1_80','2_00'],
        [('l_dn1_10','l_dnh1_1'), ('l_dn1_40','h_dnh1_4'), ('l_dn1_60','h_dnh1_6'), ('l_dn2_00','h_dnh2_0')])
echelle('l_q', ['2_90','2_80','2_70','2_60','2_50','2_40','2_25','2_10','2_00'],
        [('l_q2_50','h_q2_5'), ('l_q2_25','h_q2_25'), ('l_q2_00','h_q2_0')])
# 3. leviers rapportés à ref (branche la moins chère calculée à chaque cran)
print('\nLeviers vs ref (coût) :')
for n, O in (('l_dn1_20', R), ('l_dn2_00', R), ('l_q2_60', R), ('l_q2_00', R), ('l_hf1_4', R37), ('l_hf1_5', R37)):
    r = O[n]; print(f"  {n} : R0 {pc(g(r,R0),g(ref,R0))}, coût {pc(g(r,C),g(ref,C))}, Pinj {f(g(r,P),2)}")
for a, b in (('l_dn1_25','l_dn1_20'), ('l_q2_50','l_q2_60')):
    print(f"  saut {b} → {a} : R0 {pc(g(R[a],R0),g(R[b],R0))}, coût {pc(g(R[a],C),g(R[b],C))}")
# premier cran Pinj 200 moins cher que le dernier point Pinj 75
for pref, last in (('l_dn', 'l_dn1_20'), ('l_q', 'l_q2_60')):
    moins = [n for n in R if n.startswith(pref) and g(R[n], P) > 150 and g(R[n], C) < g(R[last], C)]
    print(f'  {pref} Pinj 200 moins chers que {last} : {sorted(moins)}')
# 4. points Pinj ~75 MW de 037 au-delà des sauts de 044
for n in ('l_q2_75', 'l_q2_5'):
    r = R37[n]; print(f"037 {n} : R0 {f(g(r,R0),5)}, coût {f(g(r,C),2)}, Pinj {f(g(r,P),2)} ; vs ref R0 {pc(g(r,R0),g(ref,R0))}, coût {pc(g(r,C),g(ref,C))}")
