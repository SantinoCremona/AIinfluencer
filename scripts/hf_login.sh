#!/usr/bin/env bash
# Login del CLI de Higgsfield dentro del contenedor de Claude Code (no hay navegador acá).
# 1) Este script arranca `higgsfield auth login` en segundo plano y muestra la URL.
# 2) Abrís la URL en TU navegador, iniciás sesión y el navegador termina en
#    http://localhost:8765/callback?code=...  (la página da error: es normal).
# 3) Copiás esa URL completa y corrés:  bash scripts/hf_login.sh --callback '<URL>'
#    (o se la pegás a Claude en el chat y la entrega él). Hacelo rápido: el CLI espera pocos minutos.
# La sesión queda en ~/.config/higgsfield/ (fuera del repo). Se pierde cuando el contenedor se recrea.
set -euo pipefail
export HIGGSFIELD_TELEMETRY=0
LOG="${TMPDIR:-/tmp}/hf_login.log"
WS="f0c3b07c-bcdd-4994-9607-68c06441a0a9"   # workspace "Private" (no es secreto)

if [[ "${1:-}" == "--callback" ]]; then
  url="${2:?pasá la URL del callback entre comillas}"
  [[ "$url" == http://localhost:8765/callback\?* ]] || { echo "No parece la URL del callback"; exit 1; }
  curl -s --noproxy localhost "$url" >/dev/null || true
  sleep 2; cat "$LOG" 2>/dev/null | tail -3
  higgsfield workspace set "$WS" >/dev/null 2>&1 || true
  higgsfield account status
  exit 0
fi

command -v higgsfield >/dev/null || npm install -g @higgsfield/cli
if higgsfield account status >/dev/null 2>&1; then
  echo "Ya hay sesión:"; higgsfield account status; exit 0
fi
pkill -f "higgsfield auth login" 2>/dev/null || true
nohup higgsfield auth login --port 8765 >"$LOG" 2>&1 &
# El CLI no imprime la URL: escribe un sign-in.html local con el link de OAuth adentro.
for _ in $(seq 1 30); do grep -q "sign-in.html" "$LOG" && break; sleep 0.5; done
html="$(grep -o 'file://[^ ]*sign-in.html' "$LOG" | head -1 | sed 's#^file://##')"
[[ -f "$html" ]] || { echo "No encontré el sign-in.html; ver $LOG"; exit 1; }
echo "Abrí esta URL en tu navegador e iniciá sesión:"
grep -o 'https://clerk\.higgsfield\.ai/[^"'"'"' <]*' "$html" | head -1 | sed 's/&amp;/\&/g'
echo
echo "Después: bash scripts/hf_login.sh --callback '<URL de localhost:8765 que te quedó en el navegador>'"
