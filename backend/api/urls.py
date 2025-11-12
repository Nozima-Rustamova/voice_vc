from django.urls import path
from .views import VoiceUploadListCreateView

urlpatterns = [
    path('uploads/', VoiceUploadListCreateView.as_view(), name='voice-uploads'),
]