"""Project-level views, including the homepage feed composition."""

from __future__ import annotations

from django.db.models import Avg, Count, Prefetch
from django.views.generic import TemplateView

from places.models import Place, PlaceImage


class HomeView(TemplateView):
    """Render the home page with curated and personalized place lists."""

    template_name = "home.html"

    def get_context_data(self, **kwargs):
        """Return context for the home page, including top-rated and liked places."""
        context = super().get_context_data(**kwargs)
        places = (
            Place.objects.filter(is_approved=True, is_archived=False)
            .annotate(
                avg_rating=Avg("reviews__rating"),
                likes_total=Count("likes", distinct=True),
            )
            .prefetch_related(Prefetch("images", queryset=PlaceImage.objects.all()))
            .order_by("-avg_rating")[:6]
        )

        liked_places = None
        if self.request.user.is_authenticated:
            liked_places = (
                Place.objects.filter(is_approved=True, is_archived=False, likes__user=self.request.user)
                .distinct()
                .prefetch_related("images")
                .annotate(avg_rating=Avg("reviews__rating"), likes_total=Count("likes", distinct=True))
                .order_by("-created_at")[:6]
            )

        context["places"] = places
        context["liked_places"] = liked_places
        return context


class ContributionGuidelinesView(TemplateView):
    """Render public contribution quality guidelines."""

    template_name = "policies/contribution_guidelines.html"


class ModerationPolicyView(TemplateView):
    """Render public moderation and reporting policy."""

    template_name = "policies/moderation_policy.html"


class AcceptableUsePolicyView(TemplateView):
    """Render acceptable use policy for community content."""

    template_name = "policies/acceptable_use.html"
