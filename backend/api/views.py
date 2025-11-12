from rest_framework import generics
from .models import VoiceUpload
from .serializers import VoiceUploadSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from django.db import transaction


class VoiceUploadListCreateView(generics.ListCreateAPIView):
    queryset = VoiceUpload.objects.all().order_by('-uploaded_at')
    serializer_class = VoiceUploadSerializer
    parser_classes = (MultiPartParser, FormParser)

    def perform_create(self, serializer):
        # Keep DB + file save atomic
        with transaction.atomic():
            file = self.request.data.get('file')
            original_name = None
            if file:
                original_name = getattr(file, 'name', None)
            serializer.save(original_filename=original_name)

    def create(self, request, *args, **kwargs):
        # return serializer with request context so file_url is absolute
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)