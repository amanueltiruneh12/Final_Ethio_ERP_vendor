from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView


from src.vendor.application.party.commands.create_party_command import CreatePartyCommand
from src.vendor.application.party.handlers.create_party_handler import CreatePartyHandler
from src.vendor.infrastructure.persistence.repositories import PartyRepositoryImpl,DjangoPartyRepository
from src.vendor.presentation.api.v1.serializers import CreatePartySerializer

from src.vendor.application.party.dto.list_parties_query import (
    ListPartiesQuery
)

from src.vendor.application.party.handlers.list_parties_handler import (
    ListPartiesHandler
)

from src.vendor.presentation.api.v1.serializers import PartySerializer, GetPartySerializer

import dataclasses
from uuid import UUID
from application.party.queries.get_party import GetPartyQuery
from application.party.handlers.get_party_handler import GetPartyHandler


class PartyCreateView(APIView):

    def post(self, request):

        serializer = CreatePartySerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        command = CreatePartyCommand(
            **serializer.validated_data
        )

        handler = CreatePartyHandler(
            PartyRepositoryImpl()
        )

        try:

            party = handler.handle(command)

            return Response(
                {
                    "id": str(party.id),
                    "party_code": party.party_code,
                    "party_name": party.party_name
                },
                status=status.HTTP_201_CREATED
            )

        except ValueError as ex:

            code = str(ex)

            if code == "TIN_ALREADY_EXISTS":

                return Response(
                    {
                        "error":
                        "TIN_ALREADY_EXISTS",

                        "message":
                        f"A party with TIN "
                        f"{command.tin} already exists."
                    },
                    status=409
                )

            if code == "DUPLICATE_PARTY_CODE":

                return Response(
                    {
                        "error":
                        "DUPLICATE_PARTY_CODE",

                        "message":
                        f"Party code "
                        f"{command.party_code}"
                        f" is already in use."
                    },
                    status=409
                )

            if code == "INVALID_TIN_FORMAT":

                return Response(
                    {
                        "error":
                        "INVALID_TIN_FORMAT",

                        "message":
                        "TIN must contain exactly "
                        "10 digits."
                    },
                    status=400
                )

            raise

       
class PartyListView(APIView):

    def get(self, request):

        query = ListPartiesQuery(
            search=request.GET.get("search"),
            is_active=request.GET.get("is_active"),
            page=int(request.GET.get("page", 1)),
            per_page=int(request.GET.get("per_page", 20)),
        )

        if query.is_active is not None:
            query.is_active = (
                query.is_active.lower() == "true"
            )

        result = ListPartiesHandler().handle(query)

        serializer = PartySerializer(
            result["items"],
            many=True
        )

        return Response({
            "data": serializer.data,
            "meta": {
                "total": result["total"],
                "page": query.page,
                "per_page": query.per_page
            }
        })


class GetPartyView(APIView):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Inject dependency here — easy to swap in tests
        self.handler = GetPartyHandler(
            repository=DjangoPartyRepository()
        )

    def get(self, request, party_id: UUID):

        query = GetPartyQuery(party_id=party_id)
        result = self.handler.handle(query)

        if result is None:
            return Response(
                {"error": "Party not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # dataclasses.asdict() recursively converts nested
        # dataclasses (CompanyMembershipDto) to plain dicts,
        # so the serializer can process the full tree correctly.
        serializer = GetPartySerializer(
            data=dataclasses.asdict(result)
        )
        serializer.is_valid(raise_exception=True)

        return Response(
            {"data": serializer.validated_data},
            status=status.HTTP_200_OK
        )