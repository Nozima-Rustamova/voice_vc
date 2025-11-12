from django.db import models


class VoiceUpload(models.Model):
    file = models.FileField(upload_to='uploads/')
    original_filename = models.CharField(max_length=255, blank=True)
    duration = models.FloatField(null=True, blank=True, help_text='Duration in seconds')
    sample_rate = models.IntegerField(null=True, blank=True)
    processed = models.BooleanField(default=False)
    metadata = models.JSONField(null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.original_filename or self.file.name
    

