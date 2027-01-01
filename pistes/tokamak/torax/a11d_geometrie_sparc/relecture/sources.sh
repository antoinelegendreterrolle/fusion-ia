#!/bin/bash
# A-11v, point 1 — Sources : empreintes des fichiers SPARCPublic au commit cité, comparées aux copies de geo/.
# Usage (depuis ce dossier) : bash sources.sh > sources.txt   (télécharge dans un dossier temporaire)
set -eu
C=5b913b8216d05346b22e2e1e87c2ff100761613f
B="https://raw.githubusercontent.com/cfs-energy/SPARCPublic/$C"
T=$(mktemp -d)
curl -sS -o "$T/geqdsk" "$B/PrimaryReferenceDischarge/2%20-%20SPARC_DN_PRD_freegs_20221013"
curl -sS -o "$T/popcon.csv" "$B/PrimaryReferenceDischarge/1%20-%20PRD_POPCON_20221013.csv"
curl -sS -o "$T/README.md" "$B/README.md"
echo "commit $C"
echo "téléchargé  « 2 - SPARC_DN_PRD_freegs_20221013 » : $(sha256sum < "$T/geqdsk" | cut -c1-64)"
echo "geo/SPARC_DN_PRD_freegs_20221013.geqdsk      : $(sha256sum < ../geo/SPARC_DN_PRD_freegs_20221013.geqdsk | cut -c1-64)"
echo "téléchargé  « 1 - PRD_POPCON_20221013.csv »  : $(sha256sum < "$T/popcon.csv" | cut -c1-64)"
echo "geo/PRD_POPCON_20221013.csv                  : $(sha256sum < ../geo/PRD_POPCON_20221013.csv | cut -c1-64)"
cmp -s "$T/geqdsk" ../geo/SPARC_DN_PRD_freegs_20221013.geqdsk && echo "équilibre : identique" || echo "équilibre : DIFFÉRENT"
cmp -s "$T/popcon.csv" ../geo/PRD_POPCON_20221013.csv && echo "POPCON : identique" || echo "POPCON : DIFFÉRENT"
echo "README du dépôt, ligne citée :"
grep -n "consistent with figures" "$T/README.md"
echo "POPCON, lignes de forme :"
grep -i "elongation\|triangularity" "$T/popcon.csv"
rm -rf "$T"
