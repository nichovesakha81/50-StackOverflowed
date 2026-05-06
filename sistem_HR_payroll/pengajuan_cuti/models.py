from django.conf import settings
from django.db import models


class LeaveRequest(models.Model):
	STATUS_CHOICES = [
		('Pending', 'Pending'),
		('Approved', 'Approved'),
		('Rejected', 'Rejected'),
	]

	employee = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name='leave_requests'
	)
	start_date = models.DateField()
	end_date = models.DateField()
	reason = models.TextField(max_length=1000)
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
	reviewed_by = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name='reviewed_leave_requests'
	)
	reviewed_at = models.DateTimeField(null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['-created_at']

	def __str__(self):
		return f"{self.employee.username} - {self.status}"
