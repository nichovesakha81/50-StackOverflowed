import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class PerformanceEvaluation(models.Model):
    RATING_CHOICES = [
        (1, 'Sangat Kurang'),
        (2, 'Kurang'),
        (3, 'Cukup'),
        (4, 'Baik'),
        (5, 'Sangat Baik'),
    ]
 
    evaluationId = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # karyawan yang dinilai
    employee = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='evaluations_received'
    )
    # manager/HR yang menilai
    evaluator = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='evaluations_given'
    )
    period = models.CharField(max_length=50)
    rating = models.IntegerField(choices=RATING_CHOICES)
    feedback = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
 
    class Meta:
        # satu evaluasi per karyawan per periode (tidak boleh duplikat)
        unique_together = ['employee', 'period']
        ordering = ['-created_at']
 
    def __str__(self):
        return f"Evaluasi {self.employee} - {self.period} (Rating: {self.rating})"