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
umask 022
unzip -oq intellij-platform-sdk.zip -d "$work/site"
grep -q intellij_sdk_cn "$work/site/config.json"
ssh "${ssh_opts[@]}" "$remote" "set -e; test ! -L '$root'; command -v rsync; mkdir -p '$root/images'"
# Partition the single SDK site into disjoint lists so no two streams update the same file.
cd "$work/site"
find . -type f ! -path './images/*' -name '*.html' -print0 > "$work/pages.list"
find . -type f ! -path './images/*' ! -name '*.html' -print0 > "$work/resources.list"
find images -type f -name '*_dark.*' -print0 > "$work/dark.list"
find images -type f ! -name '*_dark.*' -print0 > "$work/images.list"

sync_tree() {
  local label=$1
  echo "[$label] Checking file checksums"
  rsync -rcpz --chmod=D755,F644 --protect-args --timeout=180 --delay-updates \
    --no-inc-recursive --info=progress2,name0 --stats --outbuf=N --from0 --files-from="$work/$label.list" \
    ./ "$remote:$root/" 2>&1 |
    stdbuf -o0 tr '\r' '\n' | tee "$work/$label.log" | sed -u -e '/^$/d' -e "s/^/[$label] /"
  echo "[$label] Complete"
}

pids=()
for label in pages resources images dark; do
  sync_tree "$label" & pids+=("$!")
done
failed=0
for pid in "${pids[@]}"; do
  wait "$pid" || failed=1
done
if (( failed )); then
  echo "::error::File sync failed. Check the labeled rsync logs."
  exit 1
fi
awk '/Number of regular files transferred:/ {gsub(/,/, "", $NF); total += $NF; streams++}
     END {if (streams != 4) exit 1; print "Total files transferred: " total+0}' "$work"/*.log
