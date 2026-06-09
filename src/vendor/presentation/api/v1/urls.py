from django.urls import path
from .views import GetPartyView, PartyCreateView, PartyListView

urlpatterns = [

    path(
        'api/v1/foundation/parties/',
        PartyCreateView.as_view(),
        name='create-party'
    ),

    path(
        'api/v1/foundation/parties/list/',
        PartyListView.as_view(),
        name='party-list'
    ),
      path(
        "api/v1/foundation/parties/<uuid:party_id>/",
        GetPartyView.as_view(),
        name="get-party",
    ),

]