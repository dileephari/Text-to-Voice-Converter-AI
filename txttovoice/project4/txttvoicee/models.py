from django.db import models

class TTS(models.Model):
    text = models.TextField()
    audio_file = models.FileField(upload_to='tts/')
    created_at = models.DateTimeField(auto_now_add=True)
    language = models.CharField(max_length=10, default='en')

    def __str__(self):
        return f"TTS {self.pk} - {self.text[:30]}"