from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from . import views

urlpatterns = [
    # JWT Authentication
    path("token/", TokenObtainPairView.as_view(),
         name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(),
         name="token_refresh"),

    # Upload APIs
    path("uploads/", views.UploadListCreateView.as_view(),
         name="upload-list"),

    path("uploads/<int:pk>/",
         views.UploadDetailView.as_view(),
         name="upload-detail"),

    path("uploads/<int:pk>/preview/",
         views.UploadPreviewView.as_view(),
         name="upload-preview"),

    # REQUIRED SUMMARY API
    path("uploads/<int:pk>/summary/",
         views.DatasetSummaryView.as_view(),
         name="upload-summary"),

    # Dashboard APIs
    path("dashboard/",
         views.DashboardView.as_view(),
         name="dashboard"),

    path("equipment-stats/",
         views.EquipmentStatsView.as_view(),
         name="equipment-stats"),
]
