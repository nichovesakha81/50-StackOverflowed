from django import forms
from .models import Attendance, validate_notes


class ClockInForm(forms.Form):

    notes = forms.CharField(
        max_length=500,
        required=False,
        widget=forms.Textarea(attrs={
            'rows': 3,
            'placeholder': 'Keterangan absensi (opsional)...',
            'class': (
                'w-full px-4 py-2 border border-gray-200 rounded-xl '
                'focus:outline-none focus:ring-2 focus:ring-blue-400 '
                'text-sm resize-none'
            ),
        }),
        validators=[validate_notes],
        help_text='Maksimal 500 karakter. HTML dan script tidak diizinkan.',
    )

    def clean_notes(self):
        """Extra cleaning layer untuk field notes."""
        notes = self.cleaned_data.get('notes', '')
        if notes:
            import re, html
            # Strip tag HTML
            notes = re.sub(r'<[^>]+>', '', notes)
            # Escape karakter HTML
            notes = html.escape(notes, quote=True)
        return notes


class ClockOutForm(forms.Form):
    """
    Form Clock Out.

    Sama seperti ClockInForm, timestamp di-set oleh server.
    """
    notes = forms.CharField(
        max_length=500,
        required=False,
        widget=forms.Textarea(attrs={
            'rows': 3,
            'placeholder': 'Keterangan saat keluar (opsional)...',
            'class': (
                'w-full px-4 py-2 border border-gray-200 rounded-xl '
                'focus:outline-none focus:ring-2 focus:ring-blue-400 '
                'text-sm resize-none'
            ),
        }),
        validators=[validate_notes],
    )

    def clean_notes(self):
        notes = self.cleaned_data.get('notes', '')
        if notes:
            import re, html
            notes = re.sub(r'<[^>]+>', '', notes)
            notes = html.escape(notes, quote=True)
        return notes


class AttendanceFilterForm(forms.Form):
    """Form filter untuk list absensi (Manager/HR)."""
    date_from = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': (
                'px-3 py-2 border border-gray-200 rounded-lg text-sm '
                'focus:outline-none focus:ring-2 focus:ring-blue-400'
            ),
        }),
    )
    date_to = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': (
                'px-3 py-2 border border-gray-200 rounded-lg text-sm '
                'focus:outline-none focus:ring-2 focus:ring-blue-400'
            ),
        }),
    )
    status = forms.ChoiceField(
        required=False,
        choices=[('', 'Semua Status')] + Attendance.STATUS_CHOICES,
        widget=forms.Select(attrs={
            'class': (
                'px-3 py-2 border border-gray-200 rounded-lg text-sm '
                'focus:outline-none focus:ring-2 focus:ring-blue-400'
            ),
        }),
    )

    def clean(self):
        cleaned = super().clean()
        date_from = cleaned.get('date_from')
        date_to = cleaned.get('date_to')
        if date_from and date_to and date_from > date_to:
            raise forms.ValidationError(
                "Tanggal mulai tidak boleh lebih besar dari tanggal akhir."
            )
        return cleaned