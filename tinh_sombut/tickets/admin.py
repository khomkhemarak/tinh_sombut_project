from django.contrib import admin
from .models import Trip

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    # This makes the list view look much more professional
    list_display = ('company_name', 'transport_type', 'origin', 'destination', 'departure_time', 'price')
    list_filter = ('transport_type', 'origin', 'destination')
    search_fields = ('company_name', 'origin', 'destination')