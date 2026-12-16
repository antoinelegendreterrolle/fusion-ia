"""Contrôle indépendant de calcul_consommation_tritium.py (relecture V-03, 2026-12-16).

Recalcule Q(D-T) à partir des masses NUCLÉAIRES CODATA fournies par scipy.constants
(deutéron, triton, alpha, neutron) au lieu des masses atomiques recopiées dans le script
d'origine, puis la consommation de tritium (masse du triton) par GW de fusion.
Lancer : python -I ce_fichier.py (nécessite scipy).
"""
import scipy
from scipy import constants as c

p = c.physical_constants
m_d, m_t, m_a, m_n = (p[k][0] for k in ("deuteron mass in u", "triton mass in u",
                                         "alpha particle mass in u", "neutron mass in u"))
q_mev = (m_d + m_t - m_a - m_n) * p["atomic mass constant energy equivalent in MeV"][0]
annee = 365.25 * 86400
kg_an_gw = 1e9 * annee / (q_mev * 1e6 * c.e) * m_t * p["atomic mass constant"][0]
print(f"scipy {scipy.__version__}")
print(f"Q(D-T) = {q_mev:.4f} MeV")
print(f"Consommation : {kg_an_gw:.2f} kg/an par GW de fusion à pleine puissance")
