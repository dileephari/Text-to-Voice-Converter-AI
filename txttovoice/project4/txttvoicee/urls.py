from django.urls import path
from . import views



urlpatterns = [
    
    path('', views.index, name='home'),
    path("", views.index, name="index"),  # Home (just landing page)
    path("write/", views.write_text, name="write_text"),  # Page with text input
    path("processing/", views.processing_view, name="processing"),
    path("generate/", views.generate_tts, name="generate_tts"),
    path("result/<int:pk>/", views.tts_result, name="tts_result"),
    
    
]