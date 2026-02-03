from django.db import models
import os
from datetime import datetime
import pandas as pd


def upload_to(instance, filename):
    today = datetime.now()
    year = today.strftime('%Y')
    month = today.strftime('%m')
    day = today.strftime('%d')

    name, ext = os.path.splitext(filename)
    timestamp = today.strftime('%H%M%S')
    new_filename = f"{name}_{timestamp}{ext}"

    return os.path.join('uploads', year, month, day, new_filename)


class Upload(models.Model):
    file = models.FileField(upload_to=upload_to)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True, null=True)

    file_type = models.CharField(max_length=50, blank=True, null=True)
    file_size = models.IntegerField(blank=True, null=True)

    rows = models.IntegerField(default=0)
    status = models.CharField(max_length=20, default="pending")
    name = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.file.name} - {self.uploaded_at}"

    def save(self, *args, **kwargs):

        # detect file size
        if self.file and not self.file_size:
            self.file_size = self.file.size

        # detect file type
        if self.file and not self.file_type:
            _, extension = os.path.splitext(self.file.name)
            self.file_type = extension.lower().replace('.', '') if extension else 'unknown'

        # first save
        super().save(*args, **kwargs)

        # CSV processing
        try:
            if self.file and self.status == "pending":
                self.file.open()
                self.file.seek(0)  # IMPORTANT FIX

                df = pd.read_csv(
                    self.file,
                    sep=None,
                    engine="python",
                    encoding="utf-8",
                    on_bad_lines="skip"
                )

                self.rows = len(df)
                self.status = "processed"
                self.name = os.path.basename(self.file.name)

                super().save(update_fields=["rows", "status", "name"])

        except Exception as e:
            print("CSV ERROR:", e)
            self.status = "error"
            super().save(update_fields=["status"])
