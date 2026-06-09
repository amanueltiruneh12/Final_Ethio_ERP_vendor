from src.infrastructure.persistence.repositories import (
    DjangoPartyRepository
)


class ListPartiesHandler:

    def __init__(self):
        self.repository = DjangoPartyRepository()

    def handle(self, query):

        result = self.repository.list_parties(
            search=query.search,
            is_active=query.is_active,
            page=query.page,
            per_page=query.per_page
        )

        return result