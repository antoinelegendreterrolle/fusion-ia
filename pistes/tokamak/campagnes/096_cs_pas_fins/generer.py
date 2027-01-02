"""Génère campagne.json de 096 (A-06b2, suite de 095). Lancer : python -I generer.py (depuis n'importe quel dossier)."""
import json, pathlib
ICI = pathlib.Path(__file__).resolve().parent
R = {"boundu(3)": 12.0, "boundl(3)": 5.0}
CS = "stress_cs_steel_max"; DIV = "p_div_bt_q_aspect_rmajor_max_mw"
def c(nom, p=None, d=None):
    x = {"nom": nom, "params": {**R, **(p or {})}}
    if d: x["depart_de"] = d
    return x
cfg = [c("ref")]
# Chaîne de 095 reproduite (contrôle au bit près) : 750 -> 667 -> 600 -> 500 -> 450
prev = "ref"
for n, s in [("r_cs667", 667), ("r_cs600", 600), ("r_cs500", 500), ("r_cs450", 450)]:
    cfg.append(c(n, {CS: s * 1e6}, prev)); prev = n
# Même descente sous 500 par pas de 12,5 MPa (le saut de R0 de 095 entre 500 et 450 : branche ou pente ?)
prev = "r_cs500"
for s in [487.5, 475, 462.5, 450, 437.5, 425, 412.5, 400, 387.5, 375]:
    n = f"p_cs{s:g}".replace(".", "_"); cfg.append(c(n, {CS: s * 1e6}, prev)); prev = n
# Règle 4 : continuation depuis le 450 de 095 (r_cs375 de 095 : ifail 5 au pas de 75 MPa), pas de 25 MPa
prev = "r_cs450"
for s in [425, 400, 375]:
    n = f"q_cs{s}"; cfg.append(c(n, {CS: s * 1e6}, prev)); prev = n
# Chemins parallèles à 500 et 450 : direct depuis ref et à froid
for s in (500, 450):
    cfg += [c(f"d_cs{s}", {CS: s * 1e6}, "ref"), c(f"f_cs{s}", {CS: s * 1e6})]
# Divertor : la solution à froid de 095 (f_div9, Pinj 200 MW, R0 8,386) est plus petite que la chaîne (8,447).
# Revenir à la limite de la base (10) depuis elle : cette branche bat-elle ref (8,3477) ?
cfg += [c("f_div9", {DIV: 9.0}), c("b_div10", {DIV: 10.0}, "f_div9"), c("b_div9", {DIV: 9.0}, "b_div10")]
desc = ("A-06b2 (provisoire), suite de 095. Questions : (1) la Tresca du solenoide a 375 MPa (fatigue, limite/2, "
 "Auclair et al. arXiv:2606.07201 p. 10) est-elle faisable par continuation a petits pas (regle 4 ; 095 : ifail 5 au pas 450->375) ? "
 "(2) le saut de R0 de 095 entre 500 MPa (8,940 m) et 450 MPa (9,493 m, q95 quitte sa borne, dr_cs a sa borne basse) est-il un "
 "changement de branche ou la pente reelle ? chaine par pas de 12,5 MPa depuis 500, chemins directs et a froid a 500 et 450. "
 "(3) divertor : la branche Pinj 200 MW trouvee a froid en 095 (R0 8,386 m sous 9 MW T/m) donne-t-elle, ramenee a 10 MW T/m, "
 "un R0 inferieur a ref (8,347724 m) ? Base large_tokamak_rr10_IN.DAT, R0 libre 5-12 m, ref identique a 089/091/095.")
camp = {"description": desc, "base": "references/large_tokamak_rr10_IN.DAT", "configs": cfg}
(ICI / "campagne.json").write_text(json.dumps(camp, indent=1, ensure_ascii=False) + "\n")
print(len(cfg), "configurations")
