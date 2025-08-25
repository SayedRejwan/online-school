from django.db import models
from django.conf import settings
from django.utils import timezone
from courses.models import Course
class Order(models.Model):
    class Status(models.TextChoices): PAID='PAID','Paid'; REFUNDED='REFUNDED','Refunded'
    student=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders')
    course=models.ForeignKey(Course, on_delete=models.PROTECT, related_name='orders')
    amount=models.DecimalField(max_digits=8, decimal_places=2)
    status=models.CharField(max_length=12, choices=Status.choices, default=Status.PAID)
    paid_at=models.DateTimeField(default=timezone.now)
    class Meta: unique_together=[('student','course','status')]
    def __str__(self): return f"{self.student} -> {self.course} ({self.status})"
