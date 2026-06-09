from src.infrastructure.persistence.models import PartyModel
from django.db.models import Q
from uuid import UUID
class PartyRepositoryImpl:

    def exists_by_tin(self, tenant_id, tin):

        return PartyModel.objects.filter(
            tenant_id=tenant_id,
            tin=tin
        ).exists()

    def exists_by_code(self, tenant_id, party_code):

        return PartyModel.objects.filter(
            tenant_id=tenant_id,
            party_code=party_code
        ).exists()

    def create(self, party):

        return PartyModel.objects.create(
            tenant_id=party.tenant_id,
            party_code=party.party_code,
            party_name=party.party_name,
            party_type=party.party_type,
            tin=party.tin,
            phone=party.phone,
            email=party.email,
            address=party.address,
            is_active=party.is_active
        )
    
  
class DjangoPartyRepository:

    def list_parties(
        self,
        search=None,
        is_active=None,
        page=1,
        per_page=20
    ):

        queryset = PartyModel.objects.all()

        if search:
            queryset = queryset.filter(
                Q(party_name__icontains=search)
                | Q(party_code__icontains=search)
                | Q(tin__icontains=search)
            )

        if is_active is not None:
            queryset = queryset.filter(
                is_active=is_active
            )

        total = queryset.count()

        start = (page - 1) * per_page
        end = start + per_page

        records = queryset.order_by(
            "party_name"
        )[start:end]

        return {
            "items": records,
            "total": total
        }
    

    def get_by_id(self, party_id: UUID):
        
       # Returns the PartyModel with prefetched company_parties,
       # or None if not found or soft-deleted.
    
        return (
            PartyModel.objects
           # .prefetch_related("company_parties") # matches related_name above
            .filter(
                id=party_id,
                is_active=True
            )
            .first()
        )    