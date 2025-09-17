from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from gtts import gTTS
from django.http import HttpResponse
from .models import TTS  # നിങ്ങൾക്ക് TTS എന്ന മോഡൽ ഉണ്ടെന്ന് കരുതുന്നു
from gtts import gTTS
import os
from langdetect import detect, DetectorFactory

def index (request):
    return render(request, 'index.html')


def processing_view(request):
    text = request.GET.get("text", "")
    return render(request, "processing.html", {"text": text})

# Generate TTS and redirect to result
DetectorFactory.seed = 0  # langdetect reproducibility

def generate_tts(request):
    text = request.GET.get("text", "")
    if not text:
        return HttpResponse("No text provided")

    # Language detect
    try:
        lang_detected = detect(text)
    except:
        lang_detected = "en"  # fallback

    # Audio file create ചെയ്യുന്നു
    try:
        tts = gTTS(text=text, lang=lang_detected)
    except ValueError:
        return HttpResponse(f"Invalid language detected: {lang_detected}")

    filename = f"tts_{timezone.now().strftime('%Y%m%d%H%M%S')}.mp3"
    filepath = os.path.join("media/tts/", filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    tts.save(filepath)

    # DB-ൽ save
    tts_obj = TTS.objects.create(
        text=text,
        audio_file=f"tts/{filename}",
        language=lang_detected,  # DB model-ൽ language field വേണം
        created_at=timezone.now()
    )

    return redirect("tts_result", pk=tts_obj.pk)
# Result page
def tts_result(request, pk):
    tts_obj = get_object_or_404(TTS, pk=pk)
    return render(request, "tts_result.html", {"tts": tts_obj})

def write_text(request):
    return render(request, "write_text.html")  # text input form page

