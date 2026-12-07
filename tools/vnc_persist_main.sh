#!/usr/bin/env bash
# Called only after an operational workflow creates its local commit.
set -eu

for attempt in 1 2 3 4; do
  if git pull -q --rebase origin main && git push -q origin HEAD:main; then
    echo "VNC_PERSISTENCIA_OK"
    exit 0
  fi
  echo "VNC_PERSISTENCIA_TENTATIVA_FALHOU: ${attempt}/4" >&2
  if [ "$attempt" -lt 4 ]; then
    sleep 5
  fi
done

echo "VNC_PERSISTENCIA_FALHOU: commit local nao confirmado no GitHub apos 4 tentativas" >&2
exit 1
