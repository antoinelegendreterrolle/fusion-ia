"""Génère campagne.json de 095 (A-06b2). Lancer : python -I generer.py (depuis ce dossier ou non)."""
import json, pathlib
ICI = pathlib.Path(__file__).resolve().parent
R = {"boundu(3)": 12.0, "boundl(3)": 5.0}
def c(nom, p=None, d=None):
    x = {"nom": nom, "params": {**R, **(p or {})}}
    if d: x["depart_de"] = d
    return x
CS = "stress_cs_steel_max"; DIV = "p_div_bt_q_aspect_rmajor_max_mw"
DENS = "f_nd_plasma_electron_limit_max"; TAE = "f_t_alpha_energy_confinement_min"
cfg = [c("ref"),
  # Solenoide central (Tresca, base 750 MPa) : ITER 667, EU-DEMO 600 (Auclair et al. 2026, tableau 3 p. 13),
  # fatigue : limite / 2 (ibid. p. 10) -> 375 ; CHSN01 1000 (ibid. tableaux 2-3). Chaine a petits pas (regle 4).
  c("r_cs667", {CS: 6.67e8}, "ref"), c("r_cs600", {CS: 6.0e8}, "r_cs667"),
  c("r_cs500", {CS: 5.0e8}, "r_cs600"), c("r_cs450", {CS: 4.5e8}, "r_cs500"),
  c("r_cs375", {CS: 3.75e8}, "r_cs450"), c("r_cs1000", {CS: 1.0e9}, "ref"),
  c("d_cs600", {CS: 6.0e8}, "ref"), c("f_cs600", {CS: 6.0e8}), c("f_cs375", {CS: 3.75e8}),
  # Divertor : EU DEMO1 PsepBt/(q95 A R) ~ 9 MW T/m (Asakura et al. LLNL-CONF-855676, p. 6) ; base 10.
  c("r_div9", {DIV: 9.0}, "ref"), c("f_div9", {DIV: 9.0}),
  # Densite : H-mode JET-ILW/AUG restreint a fGW 0,9-1 par injection de gaz (Asakura et al. p. 6) ;
  # EU-DEMO1 fG 1,1 (Auclair et al. tableau 4 p. 13) = relachement de 089 (r_c05), non repete.
  c("r_dens090", {DENS: 0.9}, "ref"), c("f_dens090", {DENS: 0.9}),
  # Cendres : tau_He*/tau_E = 4 suffit a l'ignition stationnaire (ITER FDR 2000 ch. 4 p. 20, 093/sources_helium.md).
  c("r_tae40", {TAE: 4.0}, "ref"), c("f_tae40", {TAE: 4.0}),
  # Ensemble prudent "EU-DEMO" : CS 600, divertor 9, boitier TF 660 MPa (Kovari 2016, deja 091), densite 1,0.
  c("r_prudent", {CS: 6.0e8, DIV: 9.0, "sig_tf_case_max": 6.6e8}, "r_cs600"),
  c("f_prudent", {CS: 6.0e8, DIV: 9.0, "sig_tf_case_max": 6.6e8}),
]
desc = ("A-06b2 (provisoire). Question : avec les limites deplacees a des valeurs PUBLIEES (et non de 10 %), "
 "quel est le prix des verrous restes sans ecart publie en A-06b : solenoide central (Tresca 750 MPa de la base -> "
 "667 ITER, 600 EU-DEMO, 375 = fatigue (limite/2), 1000 CHSN01 ; Auclair et al., arXiv:2606.07201, tableaux 2-3 p. 12-13 et p. 10), "
 "divertor (PsepBt/qAR 10 -> 9 MW T/m, reference EU DEMO1, Asakura et al., LLNL-CONF-855676, p. 6), densite (1,0 -> 0,9 n_G, "
 "restriction H-mode JET-ILW/AUG 0,9-1, ibid. p. 6 ; 1,1 = EU-DEMO1 deja mesure en 089), cendres (tau_alpha/tau_E 5 -> 4, ITER FDR 2000 ch. 4 p. 20) ; "
 "et un ensemble prudent (CS 600, divertor 9, boitier TF 660). Base large_tokamak_rr10_IN.DAT, R0 libre 5-12 m, ref identique a 089/091 "
 "(controle : R0 8,347724 m, cout 535,520). Departs r_ (chaine depuis ref), d_ (direct depuis ref), f_ (a froid). "
 "A l'analyse : Delta R0 et Delta coe en %, contrainte qui prend le relais, comparaison aux prix pour 10 % de 089. "
 "q95 min et duree de palier : pas d'ecart publie (choix de conception 3,0 et 2 h), pas de config.")
camp = {"description": desc, "base": "references/large_tokamak_rr10_IN.DAT", "configs": cfg}
(ICI / "campagne.json").write_text(json.dumps(camp, indent=1, ensure_ascii=False) + "\n")
print(len(cfg), "configurations")
