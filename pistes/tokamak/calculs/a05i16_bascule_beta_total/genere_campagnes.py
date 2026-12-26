"""A-05i16 : génère les campagnes 073-084 après la bascule des 8 bases à i_beta_component = 0.

073-080 : contrôles de base (copie des 2 points de 064-071, même base).
081-084 : recalcul, sur la base basculée, des chaînes de la machine de 400 MWe qui dépassaient
βN total 3,6 avec l'ancienne convention (037, 044, 048, 056), configurations copiées à l'identique.
Usage : python -I genere_campagnes.py (depuis pistes/tokamak)."""
import json, glob, os

RAC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
C = os.path.join(RAC, 'campagnes')

def lit(num):
    d = glob.glob(os.path.join(C, f'{num}_*'))[0]
    return os.path.basename(d), json.load(open(os.path.join(d, 'campagne.json')))

def ecrit(nom, desc, base, configs):
    d = os.path.join(C, nom)
    os.makedirs(d, exist_ok=True)
    noms = {c['nom'] for c in configs}
    for c in configs:
        assert c.get('depart_de') in (None, *noms), (nom, c['nom'])
    json.dump({'description': desc, 'base': base, 'configs': configs},
              open(os.path.join(d, 'campagne.json'), 'w'), ensure_ascii=False, indent=1)
    print(nom, len(configs))

CTL = "A-05i16, controle de base. La base {b} ecrit maintenant i_beta_component = 0 (limite de Wesson betaN <= 4 li = 3,6 appliquee au beta TOTAL, alphas rapides compris, defaut de PROCESS v3.4.2 ; convention de A-05i15, calculs/a05i15_beta_total/README.md). Question : ce changement laisse-t-il inchanges les points dont le betaN total est sous 3,6 ? Les configurations {n} sont copiees a l'identique de la campagne {o} (betaN total {bn}). Critere (A-05i14) : R0, Pfus, Q et capex identiques au bit pres a un calcul anterieur de la meme configuration, ou a moins de 1e-12 en relatif. Sinon : CIMETIERE et retour a A-05i15."
import csv
cibles = [('064', '073'), ('065', '074'), ('066', '075'), ('067', '076'),
          ('068', '077'), ('069', '078'), ('070', '079'), ('071', '080')]
for o, n in cibles:
    nom_o, d = lit(o)
    rs = {r['nom']: r['betaN'] for r in csv.DictReader(open(os.path.join(C, nom_o, 'resultats.csv')))}
    b = d['base']
    court = nom_o.split('_', 1)[1].replace('ctl_beta_', '')
    bn = ', '.join(f"{c['nom']} {float(rs[c['nom']]):.3f}" for c in d['configs'])
    ecrit(f'{n}_ctl_betatot_{court}',
          CTL.format(b=b, n=', '.join(c['nom'] for c in d['configs']), o=nom_o, bn=bn), b, d['configs'])

REC = ("A-05i16, recalcul apres bascule de {b} au beta total (i_beta_component = 0, limite 4 li = 3,6 sur le betaN total). "
       "Configurations copiees a l'identique de {o} ({sel}). Question : que deviennent les conclusions de {o} ({q}) quand la limite porte sur le beta total ? "
       "Attendu : points a betaN total <= 3,6 dans {o} inchanges (bruit <= 0,04 %), points au-dessus plafonnes a 3,6 avec un R0 et un cout plus eleves "
       "(072 : densite x2 +1,39 % de capex, densite x2 + q95 2,0 +3,67 %). Comparaison point par point avec {o}.")

def selection(num, garder, q, sel):
    nom_o, d = lit(num)
    cfg = [c for c in d['configs'] if garder(c['nom'])]
    return nom_o, d['base'], cfg, q, sel

jobs = [
    ('081', '048', lambda n: True,
     "figure 7, leviers densite, q95 et hfact a 400 MWe", "les 54 configurations"),
    ('082', '056', lambda n: True,
     "addition des leviers densite et q95, palier de q95", "les 52 configurations"),
    ('083', '044', lambda n: n.startswith(('ref', 'l_dn', 'l_q')),
     "figure R0, branche Pinj 75 MW, chaines densite et q95", "controles ref*, chaines l_dn et l_q ; chaines hfact omises (betaN total <= 2,90)"),
    ('084', '037', lambda n: n.startswith(('ref', 'h_hf', 'l_hf', 'h_q', 'l_q', 'h_dnh', 'l_dnh')),
     "figure R0, relecture des verrous rr 1,0 : hfact, q95, densite", "controles ref*, chaines hf, q et dnh ; chaines champ TF, hfact bas et puissance omises (betaN total <= 2,96)"),
]
for n, o, g, q, sel in jobs:
    nom_o, b, cfg, q, sel = selection(o, g, q, sel)
    court = nom_o.split('_', 1)[1]
    ecrit(f'{n}_betatot_{court}'[:60], REC.format(b=b, o=nom_o, q=q, sel=sel), b, cfg)
