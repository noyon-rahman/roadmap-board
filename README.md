# Roadmap Board

A community roadmap board for **Learn with Sumit**. Visitors browse ideas for upcoming courses and tools, filter them by status, and submit new ones.

Built with Django 6, plain CSS, and a small progressive-enhancement script — no front-end framework.

## Features

- **Idea list** with status filters (Open, Planned, In Progress, Done)
- **Idea detail page** with a status stepper showing progress toward Done
- **Submit an idea** form with validation and a live character counter
- Server-rendered templates extending a shared `base.html`
- Light/dark palette that follows the user's OS preference
- Configurable via `.env` — SQLite in development, PostgreSQL in production

## Tech stack

| Layer | Choice |
| --- | --- |
| Framework | Django 6.1 |
| Language | Python 3.12+ |
| Package manager | [uv](https://docs.astral.sh/uv/) |
| Database | SQLite (dev) · PostgreSQL (prod) |
| Static files | WhiteNoise |
| Server | Gunicorn |

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- PostgreSQL (production only)

## Getting started

```bash
git clone https://github.com/noyon-rahman/roadmap-board.git
cd roadmap-board
```

Install dependencies:

```bash
uv sync
```

Create your local environment file:

```bash
cp .env.example .env
```

Generate a secret key and paste it into `.env` as `DJANGO_SECRET_KEY`:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Set `DJANGO_DEBUG=True` in `.env`. Leave `DATABASE_URL` empty to use SQLite.

Apply migrations, create an admin user, and run the server:

```bash
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

Open <http://127.0.0.1:8000/>. The admin is at <http://127.0.0.1:8000/admin/>.

## Environment variables

All values are read from `.env` at the project root. Variables already set in the
process environment take precedence over the file.

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `DJANGO_SECRET_KEY` | Yes | — | Secret key. The app refuses to start without it. |
| `DJANGO_DEBUG` | No | `False` | `True` for local development. |
| `DJANGO_ALLOWED_HOSTS` | No | `localhost,127.0.0.1` | Comma-separated hostnames. |
| `DATABASE_URL` | No | _(empty → SQLite)_ | `postgres://user:pass@host:5432/dbname` to use PostgreSQL. |
| `DB_SSLMODE` | No | `prefer` | PostgreSQL SSL mode; most hosts want `require`. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | No | _(empty)_ | Comma-separated origins, e.g. `https://example.com`. |
| `DJANGO_SECURE_SSL_REDIRECT` | No | `True` | Redirect http to https (production only). |
| `DJANGO_SECURE_HSTS_SECONDS` | No | `31536000` | HSTS max-age; use `0` to disable initially. |
| `DJANGO_EMAIL_BACKEND` | No | console (dev), SMTP (prod) | Dotted path to an email backend. |
| `DJANGO_EMAIL_HOST` | No | `localhost` | SMTP host. |
| `DJANGO_EMAIL_PORT` | No | `587` | SMTP port. |
| `DJANGO_EMAIL_HOST_USER` | No | _(empty)_ | SMTP username. |
| `DJANGO_EMAIL_HOST_PASSWORD` | No | _(empty)_ | SMTP password. |
| `DJANGO_EMAIL_USE_TLS` | No | `True` | Use STARTTLS. |
| `DJANGO_DEFAULT_FROM_EMAIL` | No | `no-reply@localhost` | From address for outgoing mail. |

> Passwords in `DATABASE_URL` must be percent-encoded (`@` → `%40`, `:` → `%3A`).

## Project layout

```
.
├── config/                 # Django project settings, URLs, WSGI/ASGI
│   └── settings.py         # env loading, database switch, security
├── ideas/                  # the only app
│   ├── models.py           # Idea model (title, description, status)
│   ├── views.py            # list, detail, submit
│   ├── urls.py
│   ├── templates/ideas/
│   │   ├── base.html       # shared shell
│   │   ├── index.html      # idea list + filters
│   │   ├── detail.html     # single idea + stepper
│   │   └── new.html        # submit form
│   └── static/ideas/       # main.css, main.js
├── manage.py
├── pyproject.toml
└── .env.example
```

## Routes

| URL | Name | View |
| --- | --- | --- |
| `/` | `idea_list` | List ideas; `?status=<open\|planned\|in_progress\|done>` filters |
| `/ideas/new/` | `idea_new` | Submit a new idea |
| `/ideas/<pk>/` | `idea_detail` | Single idea |
| `/admin/` | — | Django admin |

## Data model

`ideas.Idea`

| Field | Type | Notes |
| --- | --- | --- |
| `title` | CharField(120) | Required |
| `description` | TextField | Optional |
| `status` | CharField | One of `open`, `planned`, `in_progress`, `done`; defaults to `open` |
| `created_at` | DateTimeField | Set automatically |

Ideas are managed at `/admin/` through `IdeaAdmin` (list columns, inline status
editing, status filters, and search by title or description).

## Running tests

```bash
uv run python manage.py test
```

## Production

Start from a production `.env` (`DJANGO_DEBUG=False`, a real `DJANGO_ALLOWED_HOSTS`,
and `DATABASE_URL` pointing at PostgreSQL), then:

```bash
uv sync --no-dev
uv run python manage.py migrate
uv run python manage.py collectstatic --noinput
uv run gunicorn config.wsgi:application
```

`collectstatic` writes to `staticfiles/`, which WhiteNoise serves. With `DEBUG=False`
the settings also enforce HTTPS redirects, secure cookies, HSTS, and other security
headers.

Verify the deployment configuration before going live:

```bash
uv run python manage.py check --deploy
```

## License

No license has been added yet. All rights reserved by the author.
