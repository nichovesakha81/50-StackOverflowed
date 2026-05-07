import html
import re
from django.db import models
from django.conf import settings
from django.utils import timezone
from django.core.exceptions import ValidationError


def sanitize_text_input(value: str) -> str:
    """
    [1a, 1b] Sanitasi dan escape semua input teks dari pengguna.
    - Strip karakter HTML/script berbahaya
    - Escape karakter khusus HTML
    - Gunakan allowlist approach untuk karakter yang diizinkan
    """
    if not value:
        return value

    # Hapus semua tag HTML terlebih dahulu (termasuk <script>, <img onerror=...>, dsb.)
    value = re.sub(r'<[^>]+>', '', value)

    # Escape karakter HTML yang tersisa (&, <, >, ", ')
    value = html.escape(value, quote=True)

    # Hapus karakter kontrol non-printable (kecuali newline & tab yg valid)
    value = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', value)

    # Batasi panjang untuk mencegah buffer overflow / DoS
    return value[:500]


def validate_notes(value: str):
    """
    Validator tambahan untuk field notes. Menolak pola berbahaya
    sebelum sanitasi dilakukan (defense-in-depth).
    """
    dangerous_patterns = [
        r'<script',
        r'javascript:',
        r'on\w+\s*=',       # onclick=, onerror=, dsb.
        r'data:text/html',
        r'vbscript:',
        r'expression\(',    # CSS expression injection
    ]
    lower_value = value.lower()
    for pattern in dangerous_patterns:
        if re.search(pattern, lower_value):
            raise ValidationError(
                "Input mengandung karakter atau pola yang tidak diizinkan."
            )


class Attendance(models.Model):

    STATUS_CHOICES = [
        ('present', 'Hadir'),
        ('late', 'Terlambat'),
        ('absent', 'Tidak Hadir'),
        ('leave', 'Cuti'),
    ]

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='attendances',
    )
    date = models.DateField()  # Di-set otomatis server-side di view

    # [Input Validation] Kedua field ini TIDAK boleh diisi dari form/client.
    # Di-set hanya via server menggunakan timezone.now() di view.
    clock_in = models.DateTimeField(null=True, blank=True)
    clock_out = models.DateTimeField(null=True, blank=True)

    # [1a, 1b] Field notes wajib disanitasi sebelum disimpan
    notes = models.TextField(
        max_length=500,
        blank=True,
        default='',
        validators=[validate_notes],
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='present',
    )
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date', '-clock_in']
        # Satu karyawan hanya bisa punya satu record absensi per hari
        unique_together = [('employee', 'date')]
        verbose_name = 'Absensi'
        verbose_name_plural = 'Absensi'

    def save(self, *args, **kwargs):
        # [1a, 1b] Sanitasi notes sebelum disimpan ke database
        if self.notes:
            self.notes = sanitize_text_input(self.notes)

        # Tentukan status berdasarkan jam clock_in (server-side logic)
        if self.clock_in and self.status not in ('leave', 'absent'):
            # Jam masuk > 09:00 dianggap terlambat
            if self.clock_in.hour >= 9 and self.clock_in.minute > 0:
                self.status = 'late'
            else:
                self.status = 'present'

        super().save(*args, **kwargs)

    def clean(self):
        # Validasi: clock_out harus setelah clock_in
        if self.clock_in and self.clock_out:
            if self.clock_out <= self.clock_in:
                raise ValidationError(
                    "Waktu clock out harus setelah clock in."
                )

    @property
    def work_duration(self):
        """Hitung durasi kerja dalam menit."""
        if self.clock_in and self.clock_out:
            delta = self.clock_out - self.clock_in
            return int(delta.total_seconds() / 60)
        return None

    @property
    def is_clocked_in(self):
        return self.clock_in is not None and self.clock_out is None

    def __str__(self):
        return (
            f"{self.employee} - {self.date} "
            f"({'Hadir' if self.clock_in else 'Belum absen'})"
        )