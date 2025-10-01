from __future__ import annotations

from typing import List, Tuple

from django import forms

_MODEL_CHOICES: List[Tuple[str, str]] = [
    ("tiny", "tiny"),
    ("base", "base"),
    ("small", "small"),
    ("medium", "medium"),
    ("large", "large"),
]


class TranscriptionForm(forms.Form):
    audio_file = forms.FileField(
        label="Audio file",
        help_text="Upload an audio file to transcribe.",
    )
    model_size = forms.ChoiceField(
        label="Model",
        choices=_MODEL_CHOICES,
        initial="small",
        help_text="Smaller models are faster but less accurate.",
    )
    language = forms.CharField(
        label="Language",
        required=False,
        help_text="Optional ISO 639-1 language code (auto-detection when left blank).",
    )
