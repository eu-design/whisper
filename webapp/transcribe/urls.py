from __future__ import annotations

from django.urls import path

from . import views

app_name = "transcribe"

urlpatterns = [
    path("", views.transcription_view, name="home"),
]
