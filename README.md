# django-hangar

Django template for hangar. Includes `psycopg2-binary` + `dj-database-url` so an
attached managed Postgres (injected as `DATABASE_URL`) works out of the box — the
bare render-examples/django sample omits the Postgres driver and crashes with
`ImproperlyConfigured: Error loading psycopg2`. A `release:` process runs
migrations; `web:` serves `gunicorn hangarproj.wsgi` on `$PORT`.
