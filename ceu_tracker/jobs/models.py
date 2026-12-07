from django.db import models


class Job(models.Model):
    SERVICE_CHOICES = [
        ("CCTV", "CCTV install"),
        ("RFID", "RFID setup"),
        ("Repair", "Repair"),
    ]
    STATUS_CHOICES = [
        ("Requested", "Requested"),
        ("Site visit", "Site visit"),
        ("Quote", "Quote"),
        ("Install", "Install"),
        ("Done", "Done"),
    ]

    client_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)
    service_type = models.CharField(max_length=20, choices=SERVICE_CHOICES)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Requested")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.client_name} - {self.service_type} ({self.status})"