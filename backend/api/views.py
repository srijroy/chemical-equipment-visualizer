from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.shortcuts import get_object_or_404

from .models import Upload
from .serializers import UploadSerializer

import pandas as pd
import os


# ==============================
# Upload list + create
# ==============================
class UploadListCreateView(generics.ListCreateAPIView):
    queryset = Upload.objects.all().order_by("-uploaded_at")
    serializer_class = UploadSerializer
    parser_classes = (MultiPartParser, FormParser)

    def perform_create(self, serializer):
        upload = serializer.save()

        try:
            if upload.file:
                # read using file path (safer)
                df = pd.read_csv(
                    upload.file.path,
                    sep=None,
                    engine="python",
                    encoding="utf-8",
                    on_bad_lines="skip",
                )

                upload.rows = len(df)
                upload.status = "processed"
                upload.name = upload.file.name

                upload.save(update_fields=["rows", "status", "name"])

        except Exception as e:
            print("CSV ERROR:", e)
            upload.status = "error"
            upload.save(update_fields=["status"])


# ==============================
# Upload detail/delete
# ==============================
class UploadDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Upload.objects.all()
    serializer_class = UploadSerializer


# ==============================
# CSV Preview API
# ==============================
class UploadPreviewView(APIView):
    def get(self, request, pk):
        upload = get_object_or_404(Upload, pk=pk)

        try:
            df = pd.read_csv(
                upload.file.path,
                sep=None,
                engine="python",
                on_bad_lines="skip",
            )

            preview = df.head(20).to_dict(orient="records")

            return Response({
                "columns": list(df.columns),
                "rows": preview,
                "total_rows": len(df),
            })

        except Exception as e:
            return Response(
                {"error": f"Preview failed: {str(e)}"},
                status=400,
            )


# ==============================
# Dashboard summary
# ==============================
# ==============================
# Dashboard summary
# ==============================
class DashboardView(APIView):
    def get(self, request):
        uploads = Upload.objects.filter(status="processed")

        total_uploads = uploads.count()

        total_rows = 0

        for upload in uploads:
            try:
                df = pd.read_csv(
                    upload.file.path,
                    sep=None,
                    engine="python",
                    on_bad_lines="skip",
                )
                total_rows += len(df)
            except:
                pass

        recent_uploads = UploadSerializer(
            uploads.order_by("-uploaded_at")[:5],
            many=True
        ).data

        return Response({
            "total_uploads": total_uploads,
            "data_points": total_rows,
            "recent_uploads": recent_uploads,
        })


# ==============================
# Dataset Summary API
# ==============================
class DatasetSummaryView(APIView):
    def get(self, request, pk):
        upload = get_object_or_404(Upload, pk=pk)

        df = pd.read_csv(
            upload.file.path,
            sep=None,
            engine="python",
            on_bad_lines="skip",
        )

        summary = {
            "total_equipment": len(df),
            "avg_flowrate": df["Flowrate"].mean()
                if "Flowrate" in df else 0,
            "avg_pressure": df["Pressure"].mean()
                if "Pressure" in df else 0,
            "avg_temperature": df["Temperature"].mean()
                if "Temperature" in df else 0,
            "type_distribution": df["Type"].value_counts().to_dict()
                if "Type" in df else {},
        }

        return Response(summary)


# ==============================
# Equipment stats (placeholder)
# ==============================
class EquipmentStatsView(APIView):
    def get(self, request):
        return Response({
            "total_equipment": 0,
            "by_category": {},
            "status_distribution": {},
        })
