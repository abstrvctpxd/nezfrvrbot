# nezfrvrbot
Bot to help maximize Loggy3 earnings

## Development

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Loggy3 automation

Set the API environment variables once Loggy3 API details are available:

```bash
export LOGGY3_API_URL="https://api.example.com"
export LOGGY3_API_TOKEN="your-token"
```

Create or edit scheduled actions in Django Admin at `http://127.0.0.1:8000/admin/`.
New actions are disabled by default and must be explicitly enabled after verification.

Run actions manually or from a system cron job:

```bash
.venv/bin/python manage.py run_scheduled_actions
```
