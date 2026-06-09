import dataclasses
from uuid import UUID
from typing import Optional

from application.party.queries.get_party import GetPartyQuery
from application.party.dto.get_party_dto import GetPartyDto, CompanyMembershipDto
from domain.parties.repositories.party_repository import PartyRepository


class GetPartyHandler:

    def __init__(self, repository: PartyRepository):
        self.repository = repository

    def handle(self, query: GetPartyQuery) -> Optional[GetPartyDto]:

        party = self.repository.get_by_id(query.party_id)

        if not party:
            return None

        memberships = [
            CompanyMembershipDto(
                company_party_id=str(cp.id),
                company_id=str(cp.company_id),
                is_vendor=cp.is_vendor,
                is_customer=cp.is_customer,
                is_active=cp.is_active,
            )
            for cp in party.company_parties.all()
        ]

        return GetPartyDto(
            id=str(party.id),
            party_code=party.party_code,
            party_name=party.party_name,
            tin=party.tin,
            phone=party.phone,
            email=party.email,
            address=party.address,
            is_active=party.is_active,
            created_at=party.created_at.isoformat(),
            updated_at=party.updated_at.isoformat(),
            company_memberships=memberships,
        )