from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import TYPE_CHECKING, Any, Dict

from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from .forms import TranscriptionForm

if TYPE_CHECKING:
    import whisper


@lru_cache(maxsize=4)
def _load_model(model_size: str) -> "whisper.Whisper":
    from whisper import load_model

    return load_model(model_size)


def transcription_view(request: HttpRequest) -> HttpResponse:
    context: Dict[str, Any] = {"form": TranscriptionForm()}

    if request.method == "POST":
        form = TranscriptionForm(request.POST, request.FILES)
        context["form"] = form

        if form.is_valid():
            media_root = Path(settings.MEDIA_ROOT)
            media_root.mkdir(parents=True, exist_ok=True)
            fs = FileSystemStorage(location=str(media_root))
            uploaded_file = form.cleaned_data["audio_file"]
            filename = fs.save(uploaded_file.name, uploaded_file)
            file_path = Path(fs.path(filename))

            try:
                model_size = form.cleaned_data["model_size"]
                language = form.cleaned_data["language"] or None
                model = _load_model(model_size)
                result = model.transcribe(str(file_path), language=language)
                context["transcript"] = result.get("text", "").strip()
                context["segments"] = result.get("segments", [])
            except Exception as exc:  # noqa: BLE001
                form.add_error(None, f"Transcription failed: {exc}")
            finally:
                if file_path.exists():
                    file_path.unlink()
    return render(request, "transcribe/transcription.html", context)
