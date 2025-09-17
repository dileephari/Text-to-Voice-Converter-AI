from django.contrib import admin
from .models import TTS

@admin.register(TTS)
class TTSAdmin(admin.ModelAdmin):
    list_display = ("id", "short_text", "created_at", "audio_file")
    search_fields = ("text",)
    ordering = ("-created_at",)

    def short_text(self, obj):
        return obj.text[:40] + ("..." if len(obj.text) > 40 else "")
    short_text.short_description = "Text"
