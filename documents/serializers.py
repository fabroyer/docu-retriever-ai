"""
Serialize data into json and validate uploaded documents.
"""

from rest_framework import serializers
from .models import Document

class DocumentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Document
        fields = ["id", "original_name", "status", "file", "uploaded_at"]
        read_only_fields = ["id", "original_name", "status", "uploaded_at"]

    # Check that the uploaded file has a PDF extension and set a maximum size.
    def validate_file(self, value):
        if not value.name.lower().endswith(".pdf"):
            raise serializers.ValidationError("File must be PDF.")
        max_size = 20 * 1024 * 1024

        if value.size > max_size:
            raise serializers.ValidationError("File too large.")
        return value

    # Extract the uploaded file and store its original filename.
    def create(self, validated_data):
        uploaded_file = validated_data["file"]
        validated_data["original_name"] = uploaded_file.name
        # call the parent class create() method to save the document.
        return super().create(validated_data)