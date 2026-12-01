"""Juge officiel de la piste ConStellaration.

NE PAS MODIFIER (voir CLAUDE.md). Ce script appelle les fonctions de score de
`constellaration==0.2.6`, la version utilisée par le leaderboard Hugging Face.
Un score calculé ici est donc directement comparable au leaderboard.

Usage :
    python -I pistes/constellaration/evaluate.py geometrical  chemin/boundary.json
    python -I pistes/constellaration/evaluate.py simple_to_build chemin/boundary.json
    python -I pistes/constellaration/evaluate.py mhd_stable   chemin/boundaries.json
Options :
    --approche NOM   nom de l'approche (dossier approches/NOM) pour le journal
    --update-best    copie la solution dans best/ si elle bat le record actuel

Sortie : une ligne JSON sur stdout + ajout dans results/evaluations.jsonl
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.metadata
import json
import shutil
import sys
import time
from pathlib import Path

VERSION_ATTENDUE = "0.2.6"
ICI = Path(__file__).resolve().parent
PROBLEMES = ("geometrical", "simple_to_build", "mhd_stable")


def verifier_version() -> None:
    version = importlib.metadata.version("constellaration")
    if version != VERSION_ATTENDUE:
        sys.exit(
            f"ERREUR : constellaration=={version} installé, il faut "
            f"=={VERSION_ATTENDUE} (version du leaderboard). Lancer scripts/setup.sh."
        )


def evaluer(probleme: str, fichier: Path) -> dict:
    from constellaration import problems
    from constellaration.geometry import surface_rz_fourier

    texte = fichier.read_text()
    if probleme == "mhd_stable":
        frontieres = [
            surface_rz_fourier.SurfaceRZFourier.model_validate_json(b)
            for b in json.loads(texte)
        ]
        res = problems.MHDStableQIStellarator().evaluate(frontieres)
        return {
            "score": res.score,
            "feasibility": res.feasibility,
            "objectives": res.objectives,
        }
    frontiere = surface_rz_fourier.SurfaceRZFourier.model_validate_json(texte)
    if probleme == "geometrical":
        res = problems.GeometricalProblem().evaluate(frontiere)
    else:
        res = problems.SimpleToBuildQIStellarator().evaluate(frontiere)
    return {
        "score": res.score,
        "feasibility": res.feasibility,
        "objective": res.objective,
        "minimize_objective": res.minimize_objective,
    }


def meilleur_actuel(probleme: str) -> float:
    record = ICI / "best" / f"{probleme}.score.json"
    if not record.exists():
        return 0.0
    return float(json.loads(record.read_text())["score"])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("probleme", choices=PROBLEMES)
    parser.add_argument("fichier", type=Path)
    parser.add_argument("--approche", default="non_renseignee")
    parser.add_argument("--update-best", action="store_true")
    args = parser.parse_args()

    verifier_version()
    debut = time.time()
    resultat = evaluer(args.probleme, args.fichier)
    ligne = {
        "date": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "probleme": args.probleme,
        "approche": args.approche,
        "fichier": str(args.fichier),
        "sha256": hashlib.sha256(args.fichier.read_bytes()).hexdigest()[:16],
        "duree_s": round(time.time() - debut, 1),
        "constellaration": VERSION_ATTENDUE,
        **resultat,
    }

    record_precedent = meilleur_actuel(args.probleme)
    ligne["record_precedent"] = record_precedent
    ligne["nouveau_record"] = resultat["score"] > record_precedent
    if args.update_best and ligne["nouveau_record"]:
        suffixe = "boundaries.json" if args.probleme == "mhd_stable" else "boundary.json"
        shutil.copyfile(args.fichier, ICI / "best" / f"{args.probleme}.{suffixe}")
        (ICI / "best" / f"{args.probleme}.score.json").write_text(
            json.dumps(ligne, indent=2, ensure_ascii=False) + "\n"
        )

    (ICI / "results").mkdir(exist_ok=True)
    with (ICI / "results" / "evaluations.jsonl").open("a") as f:
        f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
    print(json.dumps(ligne, ensure_ascii=False))


if __name__ == "__main__":
    main()
