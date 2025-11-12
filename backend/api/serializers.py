from rest_framework import serializers
from .models import VoiceUpload


class VoiceUploadSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = VoiceUpload
        fields = [
            'id', 'file', 'file_url', 'original_filename', 'duration', 'sample_rate',
            'processed', 'metadata', 'uploaded_at'
        ]
        read_only_fields = ['id', 'file_url', 'duration', 'sample_rate', 'processed', 'uploaded_at']

    def get_file_url(self, obj):
        request = self.context.get('request')
        if not obj.file:
            return None
        if request is None:
            return obj.file.url
        return request.build_absolute_uri(obj.file.url)
