#!/usr/bin/env bash
set -euo pipefail

APP_DIR="${APP_DIR:-/opt/pickleball-intel}"
DATA_DIR="${DATA_DIR:-$APP_DIR/data}"
DB_PATH="${DB_PATH:-$DATA_DIR/reclub_kl.db}"
SEEDS_PATH="${SEEDS_PATH:-$DATA_DIR/seed_urls.json}"
WEB_ROOT="${WEB_ROOT:-/var/www/html}"
OUT_JSON="${OUT_JSON:-$WEB_ROOT/market_insights_data.json}"
BACKUP_DIR="${BACKUP_DIR:-$APP_DIR/backups}"
LOG_DIR="${LOG_DIR:-$APP_DIR/logs}"
LOCK_FILE="${LOCK_FILE:-/tmp/pickleball_daily.lock}"

mkdir -p "$DATA_DIR" "$BACKUP_DIR" "$LOG_DIR"

exec 9>"$LOCK_FILE"
if ! flock -n 9; then
  echo "[$(date -u +%FT%TZ)] Another daily run is already in progress. Exiting."
  exit 0
fi

LOG_FILE="$LOG_DIR/daily_$(TZ=Asia/Kuala_Lumpur date +%Y-%m-%d).log"
exec > >(tee -a "$LOG_FILE") 2>&1

echo "=== [$(TZ=Asia/Kuala_Lumpur date '+%Y-%m-%d %H:%M:%S MYT')] Starting daily collection ==="

python3 "$APP_DIR/collect_reclub_kl.py" \
  --db "$DB_PATH" \
  --seeds "$SEEDS_PATH" \
  --skip-flat-files \
  --max-workers 4 \
  --delay 0.3

echo "=== Exporting market_insights_data.json atomically ==="
python3 "$APP_DIR/export_market_json.py" \
  --db "$DB_PATH" \
  --out "$OUT_JSON"

echo "=== Creating compressed SQLite backup ==="
TODAY_MYT="$(TZ=Asia/Kuala_Lumpur date +%Y-%m-%d)"
BACKUP_DB="$BACKUP_DIR/reclub_kl_${TODAY_MYT}.db"
python3 -c "
import sqlite3
src = sqlite3.connect('$DB_PATH')
dst = sqlite3.connect('$BACKUP_DB')
src.backup(dst)
dst.close()
src.close()
"
gzip -f "$BACKUP_DB"
find "$BACKUP_DIR" -name "reclub_kl_*.db.gz" -mtime +30 -delete

echo "=== [$(TZ=Asia/Kuala_Lumpur date '+%Y-%m-%d %H:%M:%S MYT')] Daily run finished ==="
