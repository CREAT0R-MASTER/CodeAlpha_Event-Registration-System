from django.contrib import admin
from .models import Event, Registration

class RegistrationInline(admin.TabularInline):
    model = Registration
    extra = 0

class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'location', 'created_at')
    inlines = [RegistrationInline]

admin.site.register(Event, EventAdmin)
admin.site.register(Registration)
