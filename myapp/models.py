from django.db import models

# Create your models here.
from django.db import models

class EmailHistory(models.Model):
    TONE_CHOICES = (
        ('Professional', 'Professional'),
        ('Friendly', 'Friendly'),
    ) 
    customer_email = models.TextField()
    generated_reply = models.TextField()
    tone = models.CharField(max_length=20, choices=TONE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.tone} - {self.created_at.strftime('%d/%m/%Y')}"
