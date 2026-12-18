#!/usr/bin/env bash
set -euo pipefail

APP_DIR="${APP_DIR:-/opt/pickleball-intel}"
DATA_DIR="${DATA_DIR:-$APP_DIR/data}"
DB_PATH="${DB_PATH:-$DATA_DIR/reclub_kl.db}"
LOG_DIR="${LOG_DIR:-$APP_DIR/logs}"
LOCK_FILE="${LOCK_FILE:-/tmp/pickleball_weekly.lock}"

mkdir -p "$DATA_DIR" "$LOG_DIR"

exec 9>"$LOCK_FILE"
if ! flock -n 9; then
  echo "[$(date -u +%FT%TZ)] Weekly discovery already running. Exiting."
  exit 0
fi

LOG_FILE="$LOG_DIR/weekly_$(TZ=Asia/Kuala_Lumpur date +%Y-%m-%d).log"
exec > >(tee -a "$LOG_FILE") 2>&1

echo "=== [$(TZ=Asia/Kuala_Lumpur date '+%Y-%m-%d %H:%M:%S MYT')] Starting weekly club discovery ==="
python3 "$APP_DIR/discover_clubs.py" --db "$DB_PATH" --max-workers 4 --delay 0.3
echo "=== [$(TZ=Asia/Kuala_Lumpur date '+%Y-%m-%d %H:%M:%S MYT')] Weekly discovery finished ==="
