#!/usr/bin/env bash
# Confere a Release real como o aluno: baixa por URL pública e roda o comando do README, sem login no GitHub.
set -u
R=robertodiasduarte/skills-by-rdd; V="$1"; D="$(mktemp -d)"; trap 'rm -rf "$D"' EXIT
mkdir "$D/cfg"; cd "$D" || exit 1; unset GH_TOKEN GITHUB_TOKEN; export GH_CONFIG_DIR="$D/cfg"
U="https://github.com/$R/releases/download/$V"
curl -fsSLO "$U/SHA256SUMS.txt" && curl -fsSLO "$U/atestado.sigstore.json" || exit 1
ruim=0; n=0
for z in $(awk '{print $2}' SHA256SUMS.txt); do
  curl -fsSLO "$U/$z" || exit 1
  gh attestation verify "$z" --repo "$R" --bundle atestado.sigstore.json >/dev/null 2>&1; rc=$?
  echo "original $z rc=$rc"; n=$((n+1)); [ "$rc" = 0 ] || ruim=1
  python3 -c 'import sys;b=bytearray(open(sys.argv[1],"rb").read());b[50]^=1;open("alterado.zip","wb").write(b)' "$z"
  gh attestation verify alterado.zip --repo "$R" --bundle atestado.sigstore.json >/dev/null 2>&1; rc=$?
  echo "1 byte alterado $z rc=$rc"; [ "$rc" != 0 ] || ruim=1
done
shasum -a 256 -c SHA256SUMS.txt || ruim=1
echo "zips: $n"; [ "$n" -gt 0 ] && [ "$ruim" = 0 ]
