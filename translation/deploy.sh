#!/usr/bin/env bash
set -euo pipefail
umask 077
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
printf '%s\n' "${PRIVATE_KEY:?}" | tr -d '\r' > "$work/id"
unset PRIVATE_KEY
root=${TARGET%/}
[[ $root =~ ^(/[a-zA-Z0-9_.-]+)*/intellij-platform-sdk$ && $root != */../* ]]
[[ $PORT =~ ^[0-9]+$ && $SSH_USER =~ ^[a-zA-Z0-9_][a-zA-Z0-9_.-]*$ && $HOST =~ ^[a-zA-Z0-9][a-zA-Z0-9.-]*$ ]]
remote="$SSH_USER@$HOST"
ssh_opts=(-o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new
          -o UserKnownHostsFile="$work/hosts" -o ConnectTimeout=25 -o ServerAliveInterval=20
          -i "$work/id" -p "$PORT")
export RSYNC_RSH="ssh ${ssh_opts[*]}"
ssh "${ssh_opts[@]}" "$remote" "set -eu; umask 022; test ! -L '$root'; mkdir -p '$root'; command -v unzip >/dev/null"
base=https://docs.namichong.com/intellij-platform-sdk
status=$(curl -sS --retry 3 --compressed -w '%{http_code}' "$base/sdk-files.json?run=$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT" -o "$work/live.json")
if [[ $status == 404 ]]; then
  # Bootstrap from the last verified pre-Actions release only on the original site.
  echo '{}' > "$work/live.json"
  if git show 727ab0e85358a2bfa6c4da98f80208a9b4b49837:intellij-platform-sdk.zip > "$work/previous.zip"; then
    if curl -fsS --compressed "$base/config.json?run=$GITHUB_RUN_ID" | cmp - <(unzip -p "$work/previous.zip" config.json); then
      python3 translation/delta.py --baseline "$work/previous.zip" > "$work/live.json"
    fi
  fi
elif [[ $status != 200 ]]; then
  echo "::error::Unexpected manifest HTTP status $status"
  exit 1
fi
python3 translation/delta.py "$work"

send_package() {
  local part=$1 archive="$work/$1.zip" dest="$root/.sdk-$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT$1.zip" digest
  digest=$(sha256sum "$archive" | cut -d' ' -f1)
  # The restricted server accepts the original rsync options only.
  echo "[$part] Uploading $(stat -c%s "$archive") bytes"
  rsync -avz "$archive" "$remote:$dest" 2>&1 |
    stdbuf -o0 tr '\r' '\n' | sed -u -e '/^$/d' -e "s/^/[$part] /"
  echo "[$part] Checking SHA-256 and unpacking"
  ssh "${ssh_opts[@]}" "$remote" "set -eu; umask 022; echo '$digest  $dest' | sha256sum -c -; unzip -oq '$dest' -d '$root'; rm -f '$dest'"
  echo "[$part] Complete"
}

pids=()
for group in 1 2 3 4; do
  if [[ -f "$work/$group.zip" ]]; then
    send_package "$group" & pids+=("$!")
  fi
done
failed=0
for pid in "${pids[@]}"; do
  wait "$pid" || failed=1
done
if (( failed )); then
  echo "::error::Incremental sync failed. See numbered rsync logs."
  exit 1
fi
# Commit the manifest only after all server-side checksum checks and extractions succeed.
if [[ -f "$work/0.zip" ]]; then
  send_package 0
fi
curl -fsS --compressed --retry 3 "$base/sdk-files.json?verify=$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT" | cmp - sdk-files.json
