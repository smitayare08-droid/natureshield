from django.contrib import admin
from .models import AnimalReport

@admin.register(AnimalReport)
class AnimalReportAdmin(admin.ModelAdmin):
    list_display = ('animal_name', 'species_type', 'location', 'date_seen', 'reporter', 'created_at')
    list_filter = ('species_type', 'date_seen')
    search_fields = ('animal_name', 'location', 'description')
