import re
import uuid

from domain.parties.entities.party import Party


class CreatePartyHandler:

    def __init__(self, repository):
        self.repository = repository

    def handle(self, command):

        if command.tin:

            if not re.fullmatch(r"\d{10}", command.tin):
                raise ValueError(
                    "INVALID_TIN_FORMAT"
                )

        if self.repository.exists_by_code(
                command.tenant_id,
                command.party_code):

            raise ValueError(
                "DUPLICATE_PARTY_CODE"
            )

        if command.tin and self.repository.exists_by_tin(
                command.tenant_id,
                command.tin):

            raise ValueError(
                "TIN_ALREADY_EXISTS"
            )

        party = Party(
            id=uuid.uuid4(),
            tenant_id=command.tenant_id,
            party_code=command.party_code,
            party_name=command.party_name,
            party_type=None,
            tin=command.tin,
            phone=command.phone,
            email=command.email,
            address=command.address,
            is_active=command.is_active
        )

        return self.repository.create(party)