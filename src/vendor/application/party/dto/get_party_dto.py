from dataclasses import dataclass
from typing import List, Optional


@dataclass
class CompanyMembershipDto:
    company_party_id: str
    company_id: str
    is_vendor: bool
    is_customer: bool
    is_active: bool


@dataclass
class GetPartyDto:
    id: str
    party_code: str
    party_name: str
    tin: Optional[str]
    phone: Optional[str]
    email: Optional[str]
    address: Optional[str]
    is_active: bool
    created_at: str
    updated_at: str
    company_memberships: List[CompanyMembershipDto]