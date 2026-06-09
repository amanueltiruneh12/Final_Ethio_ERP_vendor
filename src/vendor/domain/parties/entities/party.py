from dataclasses import dataclass
from uuid import UUID
@dataclass
class Party:
    id: UUID
    tenant_id: UUID
    party_code: str
    party_name: str
    party_type: str | None
    tin: str | None
    phone: str | None
    email: str | None
    address: str | None
    is_active: bool