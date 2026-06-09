from django.urls import path, include

urlpatterns = [
    # legacy calendar include — delegate directly to v1.calendar_engine
    path("calendar/", include("presentation.api.v1.calendar_engine.urls")),
    path("calendar-engine/", include("presentation.api.v1.calendar_engine.urls")),
    path(
        "current-financial-engine/",
        include("presentation.api.v1.current_financial_engine.urls"),
    ),
    path("item-management/", include("presentation.api.v1.item_management.urls")),
    path("receipt-management/", include("presentation.api.v1.receipt_management.urls")),
    path("tax-engine/", include("presentation.api.v1.tax_engine.urls")),
    path("vendor/", include("presentation.api.v1.vendor.urls")),
    path("profile/", include("presentation.api.v1.profile.urls")),
]
