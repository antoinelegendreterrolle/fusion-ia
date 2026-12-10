"""A-03c : écart quadratique moyen (keV ou 1e19 m-3) entre chaque variante de profil de la
campagne 028 et les profils ITER relevés sur la figure 3a d'arXiv 2408.14404
(profils_iter.py / verif_fusion_profils.py de la campagne 026). Sert à juger si une variante
« de lecture » reste compatible avec la figure. Même forme et même normalisation (moyenne
volumique de la figure) que ajuste_piedestal.py. Lancer : python -I ecart_figure.py
"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "026_iter_entrees_publiees"))
import ajuste_piedestal as a  # noqa: E402

RHO, TE, NE = a.RHO, a.TE, a.NE


def rms_t(rp=0.96, tp=3.2, at=1.5, bt=1.5):
    moy = a.v.integ(a.v.interp(RHO, TE), 800)
    t0 = a.x0_pour_moyenne(moy, tp, 1.0, rp, at, bt)
    f = a.forme(t0, tp, 1.0, rp, at, bt)
    return (sum((f(r) - d) ** 2 for r, d in zip(RHO, TE)) / len(RHO)) ** 0.5


def rms_n(rp=0.97, npd=9.34, an=0.26):
    moy = a.v.integ(a.v.interp(RHO, NE), 800)
    n0 = a.x0_pour_moyenne(moy, npd, 6.53, rp, an, 2.0)
    f = a.forme(n0, npd, 6.53, rp, an, 2.0)
    return (sum((f(r) - d) ** 2 for r, d in zip(RHO, NE)) / len(RHO)) ** 0.5


if __name__ == "__main__":
    print(f"rr10 (ajusté)  Te {rms_t():.3f} keV   ne {rms_n():.4f}e19")
    for nom, kw in (("rr10_at13", dict(at=1.3)), ("rr10_at17", dict(at=1.7)),
                    ("rr10_tp29", dict(tp=2.9)), ("rr10_tp35", dict(tp=3.5)),
                    ("rr10_tb20", dict(bt=2.0)), ("rr10_rpt094", dict(rp=0.94))):
        print(f"{nom:14s} Te {rms_t(**kw):.3f} keV")
    for nom, kw in (("rr10_np90", dict(npd=9.0)), ("rr10_an10", dict(an=0.10))):
        print(f"{nom:14s} ne {rms_n(**kw):.4f}e19")
