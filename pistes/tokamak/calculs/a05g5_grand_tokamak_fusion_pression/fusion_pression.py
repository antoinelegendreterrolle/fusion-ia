"""A-05g5 : machine de 400 MWe, fusion par unité de pression, PROCESS (piédestal) contre TORAX (passerelle A-11h).

Question : l'écart de 26-33 % de Phi = Pfus / (<p>^2 V) trouvé pour SPARC entre profils paraboliques et
profils TRANSP (A-05g4) existe-t-il entre le piédestal de PROCESS et les profils TORAX de la passerelle,
et explique-t-il une part du H ≈ 0,77 de cohérence (A-11h) ?

Calcul à la main, aucune simulation. Lancer depuis la racine du dépôt :
    python3 -I pistes/tokamak/calculs/a05g5_grand_tokamak_fusion_pression/fusion_pression.py > .../fusion_pression.txt

Sources :
- Points PROCESS : `campagnes/042_hfact_coherence_torax/resultats.jsonl` et `campagnes/043_hfact_branche_basse/
  resultats.jsonl` (ne_m3, Te_keV volumiques, Zeff, V_m3, W_J, Pfus_MW, f_nd_alpha_thermal_electron, Xe).
- Base `references/large_tokamak_rr10_IN.DAT` : alphan 1,0, alphat 1,45, tbeta 2,0, rho_ped 0,94 (n et T),
  T_ped 5,5 keV, T_sep 0,1 keV, n_sep 0,5 n_GW, n_ped 0,85 n_GW (défaut PROCESS v3.4.2, A-11b), W 5e-6.
  Profils reconstruits avec `torax/a11_passerelle/passerelle.py` (`profil_process`, mêmes formules que PROCESS,
  contrôlées en A-05g3 : W au 1e-4 près). Ti = Te (tratio 1, passerelle).
- TORAX 2.0.0 : `torax/a11h_coherence/*_scie_*_t100.json` : profils Te, Ti finaux (`profil_final`, grille
  [0, centres des 25 mailles, 1]), densité prescrite (`config.profile_conditions.n_e`, linéaire par morceaux),
  scalaires (Pfus_MW_moy2, W_J, V_m3, ne_vol_m3, Te_vol_keV : TORAX). Composition TORAX : D-T 50/50 +
  He4, Xe, W en rapports n/ne de PROCESS.
- <sigma v> D-T : Bosch & Hale 1992, coefficients de `../a02c_sparc_portee/fusion_piquage.py` ([à vérifier],
  contrôlés contre PROCESS en A-02c). E_fus 17,59 MeV [à vérifier].
Hypothèses (contrôlées en section 1 et 2) :
- élément de volume : 2 rho drho pour PROCESS (ses formules) ; pour TORAX, la géométrie CHEASE d'ITER hybride n'est
  pas enregistrée : poids effectif w(rho) ∝ rho (1 + a rho^2 + b rho^4) ajusté (moindres carrés linéaires) sur les
  seules moyennes volumiques ne_vol, Te_vol, Ti_vol que TORAX donne (21 valeurs, 7 points) ; Pfus et W de TORAX,
  non utilisés dans l'ajustement, servent de contrôle (critère du DESK : Pfus à ±2 %) ;
- dilution : charges moyennes Z_Xe, Z_W constantes, Z_Xe tiré du Zeff de PROCESS avec Z_W = 50 [à vérifier] ;
  sensibilité Z_W 40-60 donnée. Même n_DT/ne pour TORAX (TORAX calcule Z(Te) par Mavrin : écart de dilution
  absorbé dans le contrôle de Pfus).
Indicateur : Phi = Pfus / (<p>^2 V) en MW m^-3 MPa^-2, <p> = <ne Te + ni Ti> (pression thermique, celle de β et de W).
"""
import glob
import json
import os
import sys
from pathlib import Path
import numpy as np

ICI = Path(__file__).resolve().parent
PISTE = ICI.parents[1]
sys.path.insert(0, str(PISTE / "torax" / "a11_passerelle"))
import passerelle as P  # noqa: E402

KEV = 1.602176634e-16
E_FUS = 17.59e3 * KEV
N = 4000
rho = (np.arange(N) + 0.5) / N
wv = 2 * rho / N


def sigv_dt(T):
    BG, mrc2 = 34.3827, 1124656.0
    C = [1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5]
    th = T / (1 - T * (C[1] + T * (C[3] + T * C[5])) / (1 + T * (C[2] + T * (C[4] + T * C[6]))))
    xi = (BG**2 / (4 * th)) ** (1 / 3)
    return C[0] * th * np.sqrt(xi / (mrc2 * T**3)) * np.exp(-3 * xi) * 1e-6


def composition(zeff, f_he, f_xe, f_w, z_w=50.0):
    """Z_Xe tiré de Zeff (neutralité + définition), He complètement ionisé ; renvoie (Z_Xe, n_DT/ne, ni/ne)."""
    # Zeff = f_fuel + 4 f_he + z^2 f_xe + z_w^2 f_w, f_fuel = 1 - 2 f_he - z f_xe - z_w f_w
    a, b = f_xe, -f_xe
    c = 1 - 2 * f_he - z_w * f_w + 4 * f_he + z_w**2 * f_w - zeff
    z = (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)
    f_fuel = 1 - 2 * f_he - z * f_xe - z_w * f_w
    return z, f_fuel, f_fuel + f_he + f_xe + f_w


def bilan(ne, ni, te, ti, ndt, V, w=wv):
    te, ti = np.maximum(te, 1e-3), np.maximum(ti, 1e-3)
    pf = np.sum(w * (ndt / 2) ** 2 * sigv_dt(ti) * E_FUS) * V / 1e6
    p = np.sum(w * (ne * te + ni * ti)) * KEV / 1e6
    nem, tem, tim = (np.sum(w * x) for x in (ne, te, ti))
    p_moy = nem * (1 + ni.mean() / ne.mean()) * tem * KEV / 1e6
    return dict(Pfus=pf, p=p, Phi=pf / (p**2 * V), ne=nem, Te=tem, Ti=tim, W=1.5 * p * 1e6 * V, c=p / p_moy,
                Tpond=np.sum(w * ne * te) / nem)


base = P.lire_in_dat(PISTE / "references" / "large_tokamak_rr10_IN.DAT")
F_W = base["f_nd_impurity_electrons(14)"]
CAMP = {c: {json.loads(l)["nom"]: json.loads(l) for l in open(PISTE / "campagnes" / c / "resultats.jsonl")}
        for c in ("042_hfact_coherence_torax", "043_hfact_branche_basse")}
FICHIERS = sorted(glob.glob(str(PISTE / "torax" / "a11h_coherence" / "*_scie_*_t100.json")),
                  key=lambda f: json.load(open(f))["process"]["H"])
GRILLE_T = np.concatenate([[0.0], (np.arange(25) + 0.5) / 25, [1.0]])


def profils_torax(d):
    pf = d["torax"]["profil_final"]
    te = np.interp(rho, GRILLE_T, pf["T_e"]); ti = np.interp(rho, GRILLE_T, pf["T_i"])
    nd = d["config"]["profile_conditions"]["n_e"]["0.0"]
    ne = np.interp(rho, np.array([float(k) for k in nd]), np.array(list(nd.values())))
    return ne, te, ti


# Poids effectif de TORAX : ajusté sur ne_vol, Te_vol, Ti_vol (contrainte linéaire sum w (x - X) = 0)
lig, sec = [], []
for f in FICHIERS:
    d = json.load(open(f)); tx = d["torax"]
    ne, te, ti = profils_torax(d)
    for x, X in ((ne, tx["ne_vol_m3"]), (te, tx["Te_vol_keV"]), (ti, tx["Ti_vol_keV"])):
        y = (x - X) / X * wv
        lig.append([np.sum(y * rho**2), np.sum(y * rho**4)]); sec.append(-np.sum(y))
COEF = np.linalg.lstsq(np.array(lig), np.array(sec), rcond=None)[0]
wT = wv * (1 + COEF[0] * rho**2 + COEF[1] * rho**4)
wT /= wT.sum()
COEF1 = np.linalg.lstsq(np.array(lig)[:, :1], np.array(sec), rcond=None)[0]


def profils_process(pt):
    a = pt["R0_m"] / pt["A"]
    ngw = pt["Ip_MA"] / (np.pi * a**2) * 1e20
    nped = base.get("f_nd_plasma_pedestal_greenwald", P.DEFAUTS_PROCESS["f_nd_plasma_pedestal_greenwald"]) * ngw
    nsep = base["f_nd_plasma_separatrix_greenwald"] * ngw
    ne = P.profil_process(rho, pt["ne_m3"], base["alphan"], (base["radius_plasma_pedestal_density_norm"], nped, nsep), 2.0)
    te = P.profil_process(rho, pt["Te_keV"], base["alphat"], (base["radius_plasma_pedestal_temp_norm"],
                          base["temp_plasma_pedestal_kev"], base["temp_plasma_separatrix_kev"]), base.get("tbeta", 2.0))
    return ne, te


def ligne(lab, d, pf_ref=None):
    s = (f"    {lab:34s} Pfus {d['Pfus']:8.1f} MW | <p> {d['p']:.4f} MPa (x{d['c']:.3f} des moyennes) | Phi {d['Phi']:.5f} | "
         f"<ne> {d['ne']/1e19:.3f}e19 | <Te> {d['Te']:.3f} <Ti> {d['Ti']:.3f} keV (Te pondéré {d['Tpond']:.3f}) | W {d['W']/1e6:.1f} MJ")
    if pf_ref is not None:
        s += f" | Pfus de l'outil {pf_ref:.1f} MW ({100*(d['Pfus']/pf_ref-1):+.2f} %)"
    return s


print(f"Poids effectif TORAX : w ∝ rho (1 {COEF[0]:+.4f} rho^2 {COEF[1]:+.4f} rho^4) (à un seul terme : 1 {COEF1[0]:+.4f} rho^2) ;"
      f" rapport w_TORAX / (2 rho drho) : {wT[0]/wv[0]:.3f} au centre, {wT[N//2]/wv[N//2]:.3f} à rho 0,5, {wT[-1]/wv[-1]:.3f} au bord")
print(f"Contrôle : sigv(10 keV) = {sigv_dt(np.array(10.0)):.4e} m3/s ; W base {F_W} ; "
      f"rho_ped {base['radius_plasma_pedestal_temp_norm']}, alphan {base['alphan']}, alphat {base['alphat']}, tbeta {base['tbeta']}\n")
res = []
for f in FICHIERS:
    d = json.load(open(f))
    src, tx = d["source"], d["torax"]
    pt = CAMP[src["campagne"]][src["nom"]]
    sol = pt["solution"]
    f_he = sol["f_nd_alpha_thermal_electron"]
    f_xe = sol.get("f_nd_impurity_electrons(13)", base["f_nd_impurity_electrons(13)"])
    z_xe, f_dt, f_i = composition(pt["Zeff"], f_he, f_xe, F_W)
    sens = [composition(pt["Zeff"], f_he, f_xe, F_W, zw)[1] for zw in (40.0, 60.0)]
    print(f"== {src['nom']} ({src['campagne'][:3]}, H {pt['H']:.2f}, Pinj {pt['Pinj_MW']:.0f} MW) : Zeff {pt['Zeff']:.4f}, "
          f"f_He {f_he:.4f}, f_Xe {f_xe:.2e} -> Z_Xe {z_xe:.1f}, n_DT/ne {f_dt:.4f} (Z_W 40/60 : {sens[0]:.4f}/{sens[1]:.4f}), ni/ne {f_i:.4f}")

    # 1) PROCESS
    ne_p, te_p = profils_process(pt)
    dp = bilan(ne_p, f_i * ne_p, te_p, te_p, f_dt * ne_p, pt["V_m3"])
    print(ligne("PROCESS (piédestal, Ti = Te)", dp, pt["Pfus_MW"]) + f" | W PROCESS {pt['W_J']/1e6:.1f} MJ ({100*(dp['W']/pt['W_J']-1):+.2f} %)")

    # 2) TORAX : profils finaux, densité prescrite, volume TORAX
    ne_t, te_t, ti_t = profils_torax(d)
    d0 = bilan(ne_t, f_i * ne_t, te_t, ti_t, f_dt * ne_t, tx["V_m3"])
    print(ligne("TORAX, poids 2 rho drho (sans ajust.)", d0, tx["Pfus_MW_moy2"]) + f" | W {100*(d0['W']/tx['W_J_moy2']-1):+.2f} %")
    dt = bilan(ne_t, f_i * ne_t, te_t, ti_t, f_dt * ne_t, tx["V_m3"], wT)
    print(ligne("TORAX (profils finaux, poids ajusté)", dt, tx["Pfus_MW_moy2"])
          + f" | W TORAX {tx['W_J_moy2']/1e6:.1f} MJ ({100*(dt['W']/tx['W_J_moy2']-1):+.2f} %)"
          + f" | ne_vol TORAX {tx['ne_vol_m3']/1e19:.3f}e19, Te_vol {tx['Te_vol_keV']:.3f}, Ti_vol {tx['Ti_vol_keV']:.3f}")
    # Phi tiré des seuls scalaires de TORAX (Pfus, W, V : aucune hypothèse de géométrie)
    p_sc = tx["W_J_moy2"] / (1.5 * tx["V_m3"]) / 1e6
    phi_sc_t = tx["Pfus_MW_moy2"] / (p_sc**2 * tx["V_m3"])
    p_sc_p = pt["W_J"] / (1.5 * pt["V_m3"]) / 1e6
    phi_sc_p = pt["Pfus_MW"] / (p_sc_p**2 * pt["V_m3"])
    print(f"    Phi par les scalaires des outils (Pfus, W, V) : PROCESS {phi_sc_p:.5f} (<p> {p_sc_p:.4f} MPa), "
          f"TORAX {phi_sc_t:.5f} (<p> {p_sc:.4f} MPa) -> TORAX/PROCESS {phi_sc_t/phi_sc_p:.4f}")

    # 3) Décomposition (volume PROCESS partout pour isoler la forme)
    V = pt["V_m3"]
    te_pt = np.interp(rho, GRILLE_T, np.interp(GRILLE_T, rho, te_p))  # profil PROCESS vu sur la grille TORAX
    et = [("PROCESS", bilan(ne_p, f_i * ne_p, te_p, te_p, f_dt * ne_p, V)),
          ("profils PROCESS, poids TORAX", bilan(ne_t, f_i * ne_t, te_pt, te_pt, f_dt * ne_t, V, wT)),
          ("+ forme de Te TORAX (Ti = Te, même <Te>)", None),
          ("+ niveau de Te TORAX (Ti = Te)", bilan(ne_t, f_i * ne_t, te_t, te_t, f_dt * ne_t, V, wT)),
          ("+ Ti de TORAX (= TORAX)", bilan(ne_t, f_i * ne_t, te_t, ti_t, f_dt * ne_t, V, wT))]
    k = np.sum(wT * te_pt) / np.sum(wT * te_t)
    et[2] = (et[2][0], bilan(ne_t, f_i * ne_t, k * te_t, k * te_t, f_dt * ne_t, V, wT))
    print("    Décomposition de Phi (grandeur intensive : le volume n'y entre pas) :")
    for lab, e in et:
        print(f"      {lab:40s} Phi {e['Phi']:.5f} ({100*(e['Phi']/et[0][1]['Phi']-1):+6.2f} % / PROCESS) | Pfus {e['Pfus']:8.1f} MW | <p> {e['p']:.4f} MPa | <Te> {e['Te']:.3f}")
    print(f"      densité prescrite à TORAX / profil PROCESS (même rho) : écart max {100*np.max(np.abs(ne_t/ne_p-1)):.2f} %")
    res.append(dict(nom=src["nom"], H=pt["H"], Pinj=pt["Pinj_MW"], phi_p=dp["Phi"], phi_t=dt["Phi"], phi_sc_p=phi_sc_p,
                    phi_sc_t=phi_sc_t, pfp=pt["Pfus_MW"], pft=tx["Pfus_MW_moy2"], ctrl_p=dp["Pfus"] / pt["Pfus_MW"] - 1,
                    ctrl_t=dt["Pfus"] / tx["Pfus_MW_moy2"] - 1, ctrl_wt=dt["W"] / tx["W_J_moy2"] - 1, Wp=pt["W_J"], Wt=tx["W_J_moy2"], Vp=pt["V_m3"], Vt=tx["V_m3"],
                    geo=et[1][1]["Phi"] / et[0][1]["Phi"] - 1, forme=et[2][1]["Phi"] / et[1][1]["Phi"] - 1,
                    niv=et[3][1]["Phi"] / et[2][1]["Phi"] - 1, tit=et[4][1]["Phi"] / et[3][1]["Phi"] - 1, h98=tx["H98_moy2"]))
    print()

print("Synthèse : Phi TORAX / PROCESS (modèle à la main, et scalaires des outils), contrôles de Pfus")
print("  point   | H    | Pinj | Phi P   | Phi T   | T/P modèle | T/P scalaires | géométrie | forme Te | niveau Te | Ti<Te   | ctrl Pfus P | ctrl Pfus T | ctrl W T | W T/P  | Pfus T/P")
for r in res:
    print(f"  {r['nom']:7s} | {r['H']:.2f} | {r['Pinj']:4.0f} | {r['phi_p']:.4f}  | {r['phi_t']:.4f}  | {100*(r['phi_t']/r['phi_p']-1):+6.2f} %   | "
          f"{100*(r['phi_sc_t']/r['phi_sc_p']-1):+6.2f} %      | {100*r['geo']:+6.2f} %  | {100*r['forme']:+6.2f} % | {100*r['niv']:+6.2f} %  | {100*r['tit']:+6.2f} % | "
          f"{100*r['ctrl_p']:+6.2f} %    | {100*r['ctrl_t']:+6.2f} %    | {100*r['ctrl_wt']:+6.2f} % | {r['Wt']/r['Wp']:.4f} | {r['pft']/r['pfp']:.4f}")
print("\n  Pfus ∝ Phi <p>^2 V  =>  Pfus T/P = (Phi T/P) x (<p> T/P)^2 x (V T/P), <p> = W / (1,5 V).")
for r in res:
    pr = (r["Wt"] / r["Vt"]) / (r["Wp"] / r["Vp"])
    print(f"  {r['nom']:7s} : Phi {r['phi_sc_t']/r['phi_sc_p']:.4f} x <p>^2 {pr**2:.4f} x V {r['Vt']/r['Vp']:.4f} = {r['phi_sc_t']/r['phi_sc_p']*pr**2*r['Vt']/r['Vp']:.4f}"
          f" (Pfus T/P {r['pft']/r['pfp']:.4f}) ; H98 TORAX {r['h98']:.3f} contre H PROCESS {r['H']:.2f}")

print("\nPoint de cohérence (Pfus TORAX = Pfus PROCESS) sur la branche Pinj 75 MW, interpolation linéaire en H :")
br = [r for r in res if r["Pinj"] < 150]


def zero(vals):
    for a, b in zip(br, br[1:]):
        ya, yb = vals(a), vals(b)
        if ya * yb <= 0:
            return a["H"] + (b["H"] - a["H"]) * ya / (ya - yb)
    return None


cas = [("tel quel (A-11h)", lambda r: r["pft"] / r["pfp"] - 1),
       ("si Phi TORAX = Phi PROCESS (scalaires)", lambda r: r["pft"] / r["pfp"] / (r["phi_sc_t"] / r["phi_sc_p"]) - 1),
       ("si de plus V TORAX = V PROCESS", lambda r: r["pft"] / r["pfp"] / (r["phi_sc_t"] / r["phi_sc_p"]) / (r["Vt"] / r["Vp"]) - 1),
       ("si seul V TORAX = V PROCESS", lambda r: r["pft"] / r["pfp"] / (r["Vt"] / r["Vp"]) - 1)]
for lab, fn in cas:
    h = zero(fn)
    print(f"  {lab:42s} : H ≈ {h:.4f}" if h is not None else f"  {lab:42s} : hors de la plage 0,70-0,80")
