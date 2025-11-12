from django.contrib import admin
from .models import VoiceUpload


@admin.register(VoiceUpload)
class VoiceUploadAdmin(admin.ModelAdmin):
    list_display = ('id', 'original_filename', 'uploaded_at', 'processed')
    readonly_fields = ('uploaded_at',)
