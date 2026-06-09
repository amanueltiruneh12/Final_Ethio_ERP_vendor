from dataclasses import dataclass


@dataclass
class CreatePartyCommand:

    tenant_id: str

    party_code: str

    party_name: str

    tin: str | None

    phone: str | None

    email: str | None

    address: str | None

    is_active: bool