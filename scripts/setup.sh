#!/usr/bin/env bash
# Installe l'environnement du projet (Ubuntu 22.04 / 24.04).
# Usage : bash scripts/setup.sh
set -euo pipefail
cd "$(dirname "$0")/.."

if ! dpkg -s libnetcdf-dev >/dev/null 2>&1; then
  echo "Installation de libnetcdf-dev (requis par VMEC++)..."
  SUDO=""; [ "$(id -u)" -ne 0 ] && SUDO="sudo"
  $SUDO apt-get update -qq
  $SUDO apt-get install -y -qq build-essential cmake libnetcdf-dev
fi

if [ ! -d .venv ]; then
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -q --upgrade pip
# Version figée : c'est celle du leaderboard ConStellaration. Ne pas changer.
pip install -q "constellaration==0.2.6" sympy matplotlib

python -I -c "import importlib.metadata as m; v=m.version('constellaration'); assert v=='0.2.6', v; print('OK constellaration', v, '| vmecpp', m.version('vmecpp'))"
