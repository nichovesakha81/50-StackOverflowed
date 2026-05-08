from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['employee', 'date', 'clock_in', 'clock_out', 'status', 'ip_address']
    list_filter = ['status', 'date']
    search_fields = ['employee__username', 'employee__full_name']
    readonly_fields = ['clock_in', 'clock_out', 'ip_address', 'created_at', 'updated_at']
    ordering = ['-date']

    # Cegah admin mengedit timestamp secara langsung
    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser