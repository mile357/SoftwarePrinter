# Playbook: Python, SQLite & Docker Self-Hosting

> **Load when**: Building or auditing a Python standard-library backend, embedded SQLite database, or Dockerized home-server deployment.
> Complements universal principles in [`../core/architecture.md`](../core/architecture.md).

---

## 1. Python Stdlib Backend Hygiene

- **Zero External Dependencies by Default**: Prefer Python 3.9+ stdlib (`http.server.ThreadingHTTPServer`, `sqlite3`, `hashlib`, `hmac`, `secrets`, `urllib.request`, `zipfile`, `zoneinfo`, `json`, `pathlib`, `threading`) so the server still runs untouched in 5 years.
- **Portable Time Formatting**:
  - *Avoid* POSIX-only flags like `strftime("%-I:%M %p")`.
  - *Prefer* portable `strftime("%I:%M %p").lstrip("0")`.
- **Graceful Shutdown (Docker PID 1)**: Register a `signal.SIGTERM` handler so `docker stop` / PaaS redeploys close the listening socket cleanly instead of hanging 10 seconds until `SIGKILL`.
- **Lightweight Liveness Check**: Expose `GET /api/health` returning `{"ok": true}` with zero heavy disk/catalog scans.
- **Static File Serving**: Disable directory listings on static file servers, and normalize trailing slashes on `/api/*` routes.

---

## 2. SQLite Concurrency, Durability & FD Lifecycle

- **WAL Mode + Normal Durability**:
  - Set `PRAGMA journal_mode=WAL` and `PRAGMA synchronous=NORMAL` (avoids unnecessary `FULL` fsync wear on Raspberry Pi SD cards and home-server SSDs).
- **Deterministic File Descriptor Closing**:
  - *Avoid* raw `with sqlite3.connect(...) as conn:` (Python commits/rolls back the transaction but **does not close the FD**).
  - *Prefer* a `@contextlib.contextmanager` helper (`with _connect_db() as conn:`) wrapping `try: yield conn finally: conn.close()`.
- **Explicit Locking (`DB_LOCK` / `STATE_LOCK`)**:
  - Guard SQLite writes and shared in-process caches with a module-level `threading.RLock()`.
  - **Keep Crypto Outside Locks**: Run `120,000+`-iteration PBKDF2 hashing/verification *outside* `DB_LOCK` so concurrent reads and writes never stall.
- **Atomic Upserts & Parameterized SQL**:
  - 100% parameterized queries (`?`) or static DDL.
  - Use `INSERT ... ON CONFLICT DO UPDATE` rather than assuming a singleton row already exists.
- **Self-Healing Startup & Safe Fractional Math**:
  - Wrap `json.loads()` on stored blobs in a self-healing parser so corrupted JSON recovers cleanly instead of crash-looping.
  - Store fractional scales (e.g., `0.0–4.0` half-steps) as integers (`level_x2` in `0..8`) to prevent floating-point drift.
- **Live Consistent Backups**:
  - Use `sqlite3.Connection.backup()` under `DB_LOCK` for one-click `.zip` downloads, and/or automatic daily rolling snapshots (e.g., 3:00 AM with retention pruning).

---

## 3. Docker & Non-Root Self-Hosting

- **Non-Root Container User (`appuser`)**: Never run the app process as `root` inside Docker.
- **Named Volumes by Default**:
  - Default `docker-compose.yml` to **named Docker volumes** so write permissions work out of the box on Linux, Raspberry Pi, and NAS hosts without manual host `chown` friction.
  - Document host bind mounts (`./data:/app/data`) as an explicit opt-in for users who want direct host file editing.
- **Three-Tier Deployment Docs**:
  1. **Direct Run (`python3 server.py`)** — Zero config on macOS, Linux, or Raspberry Pi.
  2. **Docker Compose (`docker compose up -d`)** — Persistent named volumes, `TZ` support, healthcheck.
  3. **Reverse Proxy / PaaS / Remote Access** — Coolify, Tailscale Serve/HTTPS, Caddy/Traefik, or auth proxy guidance.
