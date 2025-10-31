from rest_framework import serializers
from .models import File


class FileSerializer(serializers.ModelSerializer):
  class Meta():
    model = File
    fields = ('line', 'filename', 'file', 'filetype', 'remark', 'content_date', 'timestamp')