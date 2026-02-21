from django.contrib import admin
from .models import Contribution

@admin.register(Contribution)
class ContributionAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "points",
        "places_added",
        "reviews_added",
        "upheld_reports_count",
        "review_restriction_active",
    )
    search_fields = ("user__username", "user__email")
    list_filter = ("review_restriction_active",)
    list_select_related = ("user",)
    ordering = ("-points",)


