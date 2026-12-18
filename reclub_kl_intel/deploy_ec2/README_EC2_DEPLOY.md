# EC2 Deployment Runbook (`lifejourneypickleball.com`)

This deploys the automated Greater KL Pickleball SQLite database + daily `T+0..T+3` JSON publisher directly onto your existing AWS EC2 (`ap-southeast-5`, Nginx 1.18). Zero external Python packages required (Python 3.12 stdlib only).

## 1. Check Nginx Web Root on EC2

SSH into your EC2 and find the exact folder serving `market_insights_data.json`:

```bash
grep -rn "market_insights_data.json" /etc/nginx/ /var/www/ 2>/dev/null || sudo find /var/www -name "market_insights_data.json"
```

Note that directory (for example `/var/www/lifejourneypickleball` or `/var/www/html`). You will set `WEB_ROOT` to that folder.

## 2. Copy Pipeline Files to `/opt/pickleball-intel`

On your EC2:

```bash
sudo mkdir -p /opt/pickleball-intel/data /opt/pickleball-intel/backups /opt/pickleball-intel/logs
sudo chown -R "$USER":"$USER" /opt/pickleball-intel
```

From your local machine (or `git pull` on EC2), copy these files from `reclub_kl_intel/` into `/opt/pickleball-intel/`:
- `db_schema.sql`
- `db_store.py`
- `collect_reclub_kl.py`
- `discover_clubs.py`
- `export_market_json.py`
- `query_kl.py`
- `dashboard_map.html`
- `data/seed_urls.json`
- `data/reclub_kl.db` (your seeded Dec 17 baseline DB)
- `deploy_ec2/` (`run_daily.sh`, `run_weekly_discovery.sh`, systemd units)

Make the shell scripts executable:

```bash
chmod +x /opt/pickleball-intel/deploy_ec2/run_daily.sh /opt/pickleball-intel/deploy_ec2/run_weekly_discovery.sh
```

## 3. Test a Manual Run First

Set `WEB_ROOT` to your actual Nginx web root from Step 1 and run once manually:

```bash
WEB_ROOT=/var/www/html /opt/pickleball-intel/deploy_ec2/run_daily.sh
```

Verify:
- `https://lifejourneypickleball.com/market_insights_data.json` shows today's `snapshot_date` and `T+0..T+3` window.
- `python3 /opt/pickleball-intel/query_kl.py --db /opt/pickleball-intel/data/reclub_kl.db --summary --runs` prints cleanly.

## 4. Enable Daily & Weekly Automation (`systemd` Timers)

Edit `Environment=WEB_ROOT=...` in `/opt/pickleball-intel/deploy_ec2/pickleball-daily.service` if your web root is not `/var/www/html`, then install and enable the timers:

```bash
sudo cp /opt/pickleball-intel/deploy_ec2/pickleball-*.service /etc/systemd/system/
sudo cp /opt/pickleball-intel/deploy_ec2/pickleball-*.timer /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now pickleball-daily.timer pickleball-weekly.timer
sudo systemctl list-timers --all | grep pickleball
```

*(Alternatively, copy lines from `crontab.example` into `crontab -e`.)*

## 5. Optional: Web SQL Browser (`Datasette` Behind Nginx Basic Auth)

If you want a private web spreadsheet/SQL viewer for `reclub_kl.db` on phone or laptop:

```bash
pip install datasette
datasette serve /opt/pickleball-intel/data/reclub_kl.db --host 127.0.0.1 --port 8001 --immutable
```

Then proxy `/db-admin/` in Nginx to `http://127.0.0.1:8001/` protected by `auth_basic` (`htpasswd`).
