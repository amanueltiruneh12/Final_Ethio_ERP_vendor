from abc import ABC, abstractmethod
from uuid import UUID

class PartyRepository(ABC):

    @abstractmethod
    def exists_by_tin(self, tenant_id, tin):
        pass

    @abstractmethod
    def exists_by_code(self, tenant_id, party_code):
        pass

    @abstractmethod
    def create(self, party):
        pass


    @abstractmethod
    def list_parties(
        self,
        search=None,
        is_active=None,
        page=1,
        per_page=20
    ):
        pass

    @abstractmethod
    def get_by_id(self, party_id: UUID):
        pass