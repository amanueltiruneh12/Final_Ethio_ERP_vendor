from dataclasses import dataclass
from uuid import UUID


@dataclass
class GetPartyQuery:
    party_id: UUID