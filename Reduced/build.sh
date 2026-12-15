#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 || ! -s "$1" ]]; then
  echo "Usage: ./build.sh /path/to/your/signing-key.der" >&2
  exit 1
fi
key=$(realpath "$1")
cd "$(dirname "$0")"
root="$HOME/.Garmin/ConnectIQ"
if [[ ! -s "$root/Devices/epix2/compiler.json" ]]; then
  echo "Install epix (Gen 2) in SDK Manager > Devices first." >&2
  exit 1
fi
sdk=$(cat "$root/current-sdk.cfg")
if ! command -v java >/dev/null; then
  echo "Set PATH to include Java." >&2
  exit 1
fi
mkdir -p bin
"$sdk/bin/monkeyc" -f monkey.jungle -d epix2 -y "$key" -o bin/SPD3510.prg -r -w
