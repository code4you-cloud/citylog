# core/context_processors.py
from django.conf import settings

def citylog(request):
    return {
        "API_CITYLOG_BASE_URL": settings.API_CITYLOG_BASE_URL,
    }
