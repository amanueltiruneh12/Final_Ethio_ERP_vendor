from dataclasses import dataclass


@dataclass
class CreatePartyDTO:

    tenant_id: str

    party_code: str

    party_name: str

    tin: str | None = None

    phone: str | None = None

    email: str | None = None

    address: str | None = None

    is_active: bool = True