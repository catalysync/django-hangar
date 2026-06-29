release: python manage.py migrate --noinput
web: gunicorn hangarproj.wsgi --bind 0.0.0.0:$PORT
