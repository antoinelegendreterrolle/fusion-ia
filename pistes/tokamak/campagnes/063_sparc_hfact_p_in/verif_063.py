"""A-02g : analyse de 063 (rr 0, P_loss sans rayonnement de coeur retiré).
1. contrôles rr 1,0 = 061 au bit près ;
2. interpolation linéaire du hfact qui redonne Pfus 140 MW et Q 11 (Creely 2020) à rr 0 ;
3. rapport hfact(rr 0)/hfact(rr 1) (rr 1 relu dans 061 par la même interpolation),
   comparé à 0,985/1,100 = 0,895 (modèle à la main de A-02d) ;
4. bilan de puissance : ce que PROCESS retire encore de P_loss à rr 0 ;
5. H98 « P_in strict » (convention de la base d'IPB98 : rien retiré, synchrotron compris).
   Dans PROCESS, W/P_loss = tau_E = hfact x tau98(P_loss), avec tau98 en P^-0,69. Au même état
   du plasma (même W), en convention stricte tau_E' = W/P_in et H' = tau_E'/tau98(P_in), d'où
   H' = hfact x (P_in/P_loss)^(-1+0,69) = hfact x (P_in/P_loss)^-0,31, avec P_in = P_loss + retiré.
   Contrôle : la même relation doit redonner le rapport hfact(rr 0)/hfact(rr 1) mesuré.
6. Même conversion appliquée aux points de référence des trois reproductions (rr 1,0).
Usage : python -I verif_063.py"""
import csv, os
ici = os.path.dirname(os.path.abspath(__file__))
lit = lambda d: list(csv.DictReader(open(os.path.join(ici, "..", d, "resultats.csv"))))
l63, l61 = lit("063_sparc_hfact_p_in"), lit("061_sparc_hfact_convention")
f = lambda r, k: float(r[k])
COLS = ["Pfus_MW", "Q", "Te_keV", "tauE_s", "Ploss_MW", "Prad_coeur_soustrait_MW", "Prad_MW",
        "Palpha_MW", "Pinj_MW", "Pohm_MW", "W_J", "betaN", "H"]

print("== 1. contrôles rr 1,0 (063) contre 061")
for fam in ("an33", "an43"):
    a = next(r for r in l63 if r["nom"] == f"ctrl_rr1_{fam}_h1050")
    b = next(r for r in l61 if r["nom"] == f"{fam}_h1050")
    diff = [k for k in a if k not in ("nom", "duree_s") and a[k] != b[k]]
    print(f"  {fam} : colonnes différentes (hors nom, durée) : {diff or 'aucune'} ; Pfus {a['Pfus_MW']}")

def interp(pts, ky, cible):
    for a, b in zip(pts, pts[1:]):
        ya, yb = f(a, ky), f(b, ky)
        if (ya - cible) * (yb - cible) <= 0:
            t = (cible - ya) / (yb - ya)
            return {k: f(a, k) + t * (f(b, k) - f(a, k)) for k in COLS}, a["nom"], b["nom"]
    return None

res = {}
for fam in ("an33", "an43"):
    p63 = sorted([r for r in l63 if r["nom"].startswith(f"rr0_{fam}") and r["statut"] == "ok"], key=lambda r: f(r, "H"))
    p61 = sorted([r for r in l61 if r["nom"].startswith(f"{fam}_h") and "fni" not in r["nom"] and r["statut"] == "ok"], key=lambda r: f(r, "H"))
    ko = [r["nom"] for r in l63 if r["nom"].startswith(f"rr0_{fam}") and r["statut"] != "ok"]
    print(f"\n== {fam} : rr 0 {len(p63)} points ok (hfact {f(p63[0],'H')}-{f(p63[-1],'H')}), échecs {ko}")
    for r in p63:
        bil = f(r, "Palpha_MW") + f(r, "Pinj_MW") + f(r, "Pohm_MW") - f(r, "Ploss_MW")
        print(f"  hfact {f(r,'H'):.3f} : Pfus {f(r,'Pfus_MW'):7.2f} Q {f(r,'Q'):6.3f} <Te> {f(r,'Te_keV'):.3f} "
              f"Ploss {f(r,'Ploss_MW'):6.3f} retiré {f(r,'Prad_coeur_soustrait_MW'):5.3f} Pa+Pinj+Pohm-Ploss {bil:5.3f}")
    for ky, cible in (("Pfus_MW", 140.0), ("Q", 11.0)):
        x0, a0, b0 = interp(p63, ky, cible)
        x1, _, _ = interp(p61, ky, cible)
        conv = lambda x: x["H"] * ((x["Ploss_MW"] + x["Prad_coeur_soustrait_MW"]) / x["Ploss_MW"]) ** -0.31
        h_strict = conv(x0); h_strict1 = conv(x1)
        res[(fam, ky)] = (x0, x1, h_strict)
        print(f"  {ky} = {cible} : hfact rr 0 {x0['H']:.4f} (entre {a0} et {b0}) ; rr 1 (061) {x1['H']:.4f} ; "
              f"rapport {x0['H']/x1['H']:.4f} (prédit 0,895)")
        print(f"     au croisement rr 0 : Pfus {x0['Pfus_MW']:.2f} Q {x0['Q']:.3f} <Te> {x0['Te_keV']:.3f} tauE {x0['tauE_s']:.4f} "
              f"Ploss {x0['Ploss_MW']:.3f} retiré {x0['Prad_coeur_soustrait_MW']:.3f} Prad {x0['Prad_MW']:.3f}")
        print(f"     au croisement rr 1 : Pfus {x1['Pfus_MW']:.2f} Q {x1['Q']:.3f} <Te> {x1['Te_keV']:.3f} tauE {x1['tauE_s']:.4f} "
              f"Ploss {x1['Ploss_MW']:.3f} retiré {x1['Prad_coeur_soustrait_MW']:.3f}")
        print(f"     Ploss rr0/rr1 {x0['Ploss_MW']/x1['Ploss_MW']:.4f} ; (Ploss rr0/rr1)^-0,31 {(x0['Ploss_MW']/x1['Ploss_MW'])**-0.31:.4f}"
              f" (à comparer au rapport des hfact) ; tauE rr0/rr1 {x0['tauE_s']/x1['tauE_s']:.4f}")
        print(f"     part retirée de P_in : rr 0 {x0['Prad_coeur_soustrait_MW']/(x0['Ploss_MW']+x0['Prad_coeur_soustrait_MW']):.3f}"
              f" ; rr 1 {x1['Prad_coeur_soustrait_MW']/(x1['Ploss_MW']+x1['Prad_coeur_soustrait_MW']):.3f}")
        print(f"     H98 « P_in strict » : depuis rr 0 {h_strict:.4f} ; depuis rr 1 {h_strict1:.4f}")

print("\n== 6. H98 en convention stricte aux points de référence (bases à rr 1,0)")
refs = [("028_iter_rr10_robustesse", "rr10", "ITER (A-03c)"), ("057_sparc_piquage_publie", "an33_q3_44", "SPARC αn 0,33, hfact 1"),
        ("057_sparc_piquage_publie", "an43_q3_44", "SPARC αn 0,43, hfact 1"), ("047_arc_eval_v2", "q95_5_6", "ARC (A-04)")]
for d, n, lab in refs:
    r = next(x for x in lit(d) if x["nom"] == n)
    pl, rt = f(r, "Ploss_MW"), f(r, "Prad_coeur_soustrait_MW")
    print(f"  {lab} ({d}/{n}) : hfact {f(r,'H'):.3f} Ploss {pl:.3f} retiré {rt:.3f} (part {rt/(pl+rt):.3f}) "
          f"-> H98 strict {f(r,'H')*((pl+rt)/pl)**-0.31:.4f} (facteur {((pl+rt)/pl)**-0.31:.4f})")
