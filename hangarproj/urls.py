from django.http import JsonResponse, HttpResponse
from django.urls import path

def home(request):
    from django.db import connection
    try:
        connection.ensure_connection()
        db = connection.vendor
    except Exception as e:
        db = "error: %s" % e
    return HttpResponse("Hello from django-hangar! DB engine: %s" % db)

def health(request):
    return JsonResponse({"status": "ok"})

urlpatterns = [path("", home), path("health", health)]
