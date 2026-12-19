"""Génère campagne.json de la campagne 050 (A-05a5). Lancer : python -I generer.py"""
import json
from pathlib import Path

R0_LIBRE = {"boundl(3)": 5.0, "boundu(3)": 12.0}
cfgs = []


def b(**kw):
    """Traduit les noms courts en clés IN.DAT."""
    m = {"plafond": "b_tf_inboard_max", "imax": "boundu(60)", "emin": "boundl(58)", "wmin": "boundl(140)"}
    return {m[k]: v for k, v in kw.items()}


def add(nom, depart, **kw):
    params = dict(R0_LIBRE)
    params.update(b(**kw))
    cfgs.append({"nom": nom, **({"depart_de": depart} if depart else {}), "params": params})


# Contrôle : base inchangée (doit redonner R0 8,34772 m, coût 535,52 : A-05h)
cfgs.append({"nom": "ref", "params": {}})
# Série plafond de champ, R0 libre (refait 005/010 sur la base rr 1,0)
add("r14", "ref", plafond=14.0)
add("r15", "r14", plafond=15.0)
add("r20", "r15", plafond=20.0)
# Bornes du conducteur seules (refait 010 sur la base rr 1,0)
add("i120", "r20", plafond=20.0, imax=120000.0)
add("i150", "i120", plafond=20.0, imax=150000.0)
add("i200", "i150", plafond=20.0, imax=200000.0)
add("e6", "r20", plafond=20.0, emin=0.006)
add("e4", "e6", plafond=20.0, emin=0.004)
add("ie_6", "i120", plafond=20.0, imax=120000.0, emin=0.006)
add("ie_4", "ie_6", plafond=20.0, imax=120000.0, emin=0.004)
# Borne qui prend le relais en 010 : dr_tf_wp_with_insulation min (boundl(140) 0,40 m)
add("w35", "r20", plafond=20.0, wmin=0.35)
add("w30", "w35", plafond=20.0, wmin=0.30)
add("iw35", "i200", plafond=20.0, imax=200000.0, wmin=0.35)
add("iw30", "iw35", plafond=20.0, imax=200000.0, wmin=0.30)
add("iew35", "ie_4", plafond=20.0, imax=120000.0, emin=0.004, wmin=0.35)
add("iew30", "iew35", plafond=20.0, imax=120000.0, emin=0.004, wmin=0.30)
# Tout relâché (200 kA, 4 mm) et wp descendue plus bas : quelle borne ou contrainte ensuite ?
add("t35", "i200", plafond=20.0, imax=200000.0, emin=0.004, wmin=0.35)
add("t30", "t35", plafond=20.0, imax=200000.0, emin=0.004, wmin=0.30)
add("t25", "t30", plafond=20.0, imax=200000.0, emin=0.004, wmin=0.25)
add("t20", "t25", plafond=20.0, imax=200000.0, emin=0.004, wmin=0.20)
# Le plafond de champ redevient-il actif quand le conducteur est libéré ?
add("t30_p14", "t30", plafond=14.0, imax=200000.0, emin=0.004, wmin=0.30)
add("t30_p16", "t30", plafond=16.0, imax=200000.0, emin=0.004, wmin=0.30)
add("t20_p14", "t20", plafond=14.0, imax=200000.0, emin=0.004, wmin=0.20)
# Départ parallèle (indépendance au chemin) : tout relâché directement depuis r20
add("t30_dir", "r20", plafond=20.0, imax=200000.0, emin=0.004, wmin=0.30)

spec = {
    "base": "references/large_tokamak_rr10_IN.DAT",
    "description": (
        "A-05a5 (Nb3Sn, base rr 1,0, R0 libre 5-12 m). Le plateau de champ crête TF "
        "(005 : B_pk ≈ 12,2 T, dérivé de la marge de la contrainte 25) tient-il quand on "
        "relâche les bornes du conducteur (c_tf_turn max 90 kA → 120-200 kA ; "
        "dx_tf_turn_steel min 8 → 4 mm) puis la borne qui prenait le relais en 010, "
        "dr_tf_wp_with_insulation min (boundl(140) 0,40 → 0,35 / 0,30 / 0,25 / 0,20 m) ? "
        "Quelle contrainte ou borne arrête ensuite, et le plafond de champ (14 ou 16 T) "
        "redevient-il actif ? Nouvelles colonnes lues dans le MFILE : B_pk_T "
        "(b_tf_inboard_peak_with_ripple, celui de la contrainte 25), B_pk_sym_T, dr_tf_wp_m, "
        "c_tf_turn_A, dx_tf_turn_steel_m. Contrôle `ref` = base inchangée (A-05h : R0 8,34772 m). "
        "Continuation par petits pas ; `t30_dir` = départ parallèle. Réponse provisoire (règle 3)."
    ),
    "configs": cfgs,
}
Path(__file__).with_name("campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(cfgs), "configurations")
