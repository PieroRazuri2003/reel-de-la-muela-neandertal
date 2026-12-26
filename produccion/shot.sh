#!/bin/bash
# uso: shot.sh carpeta_nueva tiempos...
cd "$(dirname "$0")" || exit 1
o=$1
shift
"${PY:-python3}" n1.py || exit 1
mkdir "$o" || exit 1
for k in 0 1 2 3
do
  node st.js "$o" "$k" 4 "$@" &
done
wait
