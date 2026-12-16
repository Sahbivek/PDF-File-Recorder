from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("section/<slug:slug>/", views.section, name="section"),
    path("glossary/", views.glossary, name="glossary"),
    path("glossary.json", views.glossary_json, name="glossary_json"),
]
