import uuid
import hashlib
from django.core.exceptions import ValidationError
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

class AuditLog(models.Model):
    logId = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    timestamp = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=255)
    log_hash = models.CharField(max_length=256, blank=True)

    def save(self, *args, **kwargs):
        # Hash otomatis utk cegah tampering (CWE-89/CWE-345)
        data_string = f"{self.user_id}-{self.action}-{self.timestamp}"
        self.log_hash = hashlib.sha256(data_string.encode()).hexdigest()
        super().save(*args, **kwargs)

class Payroll(models.Model):
    STATUS_CHOICES = [
        ('Draft', 'Draft'),
        ('Approved', 'Approved'),
        ('Paid', 'Paid'),
    ]
    payrollId = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    employee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payrolls')
    period = models.CharField(max_length=20) # Cth: "Mei 2026"
    
    basicSalary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    allowance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    deduction = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    totalSalary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Draft')
    signature = models.CharField(max_length=256, blank=True, null=True)

    # Relasi utk melacak siapa yg buat dan siapa yg setuju
    generatedBy = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='generated_payrolls')
    approvedBy = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_payrolls')

    def clean(self):
        # 1. Make sure total gaji logis (tidak minus)
        if self.totalSalary < 0:
            raise ValidationError("Total gaji tidak boleh negatif.")
        
        # 2. Segregation of Duties 
        if self.approvedBy and self.generatedBy == self.approvedBy:
            raise ValidationError("Pelanggaran Keamanan: Pembuat draf dan penyetuju tidak boleh orang yang sama!")

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)