#!/usr/bin/env bash
# Installe les environnements du projet (Ubuntu 22.04 / 24.04, Python >= 3.11).
# Usage : bash scripts/setup.sh [tout|process|torax|constellaration]   (défaut : tout)
# Versions figées : ne pas les changer sans une unité dédiée (voir CLAUDE.md).
set -euo pipefail
cd "$(dirname "$0")/.."
CIBLE="${1:-tout}"

PROCESS_TAG="v3.4.2"
TORAX_VERSION="2.0.0"
CONSTELLARATION_VERSION="0.2.6"

creer_venv() {  # $1 = dossier
  [ -d "$1" ] || python3 -m venv "$1"
  "$1/bin/pip" install -q --upgrade pip
}

if [[ "$CIBLE" == tout || "$CIBLE" == process ]]; then
  echo "== PROCESS $PROCESS_TAG"
  creer_venv .venv-process
  .venv-process/bin/pip install -q "git+https://github.com/ukaea/PROCESS.git@${PROCESS_TAG}"
  .venv-process/bin/python -I -c "import importlib.metadata as m; print('OK process', m.version('process'))"
fi

if [[ "$CIBLE" == tout || "$CIBLE" == torax ]]; then
  echo "== TORAX $TORAX_VERSION"
  creer_venv .venv-torax
  .venv-torax/bin/pip install -q "torax==${TORAX_VERSION}"
  .venv-torax/bin/python -I -c "import importlib.metadata as m; print('OK torax', m.version('torax'), '| jax', m.version('jax'))"
fi

if [[ "$CIBLE" == tout || "$CIBLE" == constellaration ]]; then
  echo "== constellaration $CONSTELLARATION_VERSION"
  if ! dpkg -s libnetcdf-dev >/dev/null 2>&1; then
    SUDO=""; [ "$(id -u)" -ne 0 ] && SUDO="sudo"
    $SUDO apt-get update -qq
    $SUDO apt-get install -y -qq build-essential cmake libnetcdf-dev
  fi
  creer_venv .venv
  .venv/bin/pip install -q "constellaration==${CONSTELLARATION_VERSION}" sympy matplotlib
  .venv/bin/python -I -c "import importlib.metadata as m; v=m.version('constellaration'); assert v=='${CONSTELLARATION_VERSION}', v; print('OK constellaration', v)"
fi
