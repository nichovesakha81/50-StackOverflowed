import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [
        ('Employee', 'Employee'),
        ('Manager', 'Manager'),
        ('HR', 'HR'),
        ('Finance', 'Finance'),
        ('Admin', 'System Admin'),
    ]

    userId = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    employee_code = models.CharField(max_length=10, unique=True, blank=True)
    full_name = models.CharField(max_length=255, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Employee')
    manager = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='subordinates')
    salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # membuat kode untuk masing-masing role
    def save(self, *args, **kwargs):
        if not self.employee_code:
            prefix_map = {
                'Employee': 'EMP',
                'Manager': 'MAN',
                'HR': 'HR',
                'Finance': 'FIN',
                'Admin': 'ADM',
            }

            prefix = prefix_map.get(self.role, 'USR')
            last_user = User.objects.filter(role=self.role).order_by('-employee_code').first()

            if last_user and last_user.employee_code:
                last_number = int(last_user.employee_code[-3:])
                new_number = last_number + 1
            else:
                new_number = 1
            self.employee_code = f"{prefix}{str(new_number).zfill(3)}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.full_name or self.username