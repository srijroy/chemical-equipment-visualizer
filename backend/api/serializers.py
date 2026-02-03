# backend/api/serializers.py
from rest_framework import serializers
from .models import Upload
import pandas as pd


class UploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Upload
        fields = "__all__"

    def create(self, validated_data):
        upload = Upload.objects.create(**validated_data)

        try:
            if upload.file:
                upload.file.open()
                df = pd.read_csv(upload.file)

                upload.rows = len(df)
                upload.status = "processed"
                upload.name = upload.file.name
                upload.save()

        except Exception as e:
            print("CSV ERROR:", e)
            upload.status = "error"
            upload.save()

        return upload
