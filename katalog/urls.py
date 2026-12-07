from django.urls import path

from . import views

urlpatterns = [
    path("", views.hudebnik_seznam, name="hudebnik_seznam"),
    path("hudebnici/novy/", views.hudebnik_novy, name="hudebnik_novy"),
    path("hudebnici/<int:pk>/", views.hudebnik_detail, name="hudebnik_detail"),
    path("hudebnici/<int:pk>/upravit/", views.hudebnik_upravit, name="hudebnik_upravit"),
    path("hudebnici/<int:pk>/smazat/", views.hudebnik_smazat, name="hudebnik_smazat"),
    path("hudebnici/<int:hudebnik_id>/pisne/nova/", views.pisen_nova, name="pisen_nova"),
    path("hudebnici/<int:hudebnik_id>/pisne/<int:pk>/upravit/", views.pisen_upravit, name="pisen_upravit"),
    path("hudebnici/<int:hudebnik_id>/pisne/<int:pk>/smazat/", views.pisen_smazat, name="pisen_smazat"),
]
