from django.urls import path
from .views import query_view, health_view

urlpatterns = [
    path("query/", query_view),
    path("health/", health_view),
]
