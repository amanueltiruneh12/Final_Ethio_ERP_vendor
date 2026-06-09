from rest_framework import serializers
from src.vendor.infrastructure.persistence.models import PartyModel


class CreatePartySerializer(serializers.Serializer):

    tenant_id = serializers.UUIDField()

    party_code = serializers.CharField(max_length=50)

    party_name = serializers.CharField(max_length=255)

    tin = serializers.CharField(
        required=False,
        allow_null=True
    )

    phone = serializers.CharField(
        required=False
    )

    email = serializers.EmailField(
        required=False
    )

    address = serializers.CharField(
        required=False
    )

    is_active = serializers.BooleanField(
        default=True
    )


class CompanyMembershipSerializer(serializers.Serializer):
    company_party_id = serializers.CharField()
    company_id = serializers.CharField()
    is_vendor = serializers.BooleanField()
    is_customer = serializers.BooleanField()
    is_active = serializers.BooleanField()

class GetPartySerializer(serializers.Serializer):
    id = serializers.CharField()
    party_code = serializers.CharField()
    party_name = serializers.CharField()
    tin = serializers.CharField(allow_null=True)
    phone = serializers.CharField(allow_null=True)
    email = serializers.CharField(allow_null=True)
    address = serializers.CharField(allow_null=True)
    is_active = serializers.BooleanField()
    created_at = serializers.CharField()
    updated_at = serializers.CharField()
    company_memberships = CompanyMembershipSerializer(many=True) 

class PartySerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = PartyModel

        fields = [
            "id",
            "party_code",
            "party_name",
            "tin",
            "phone",
            "email",
            "address",
            "is_active",
            "created_at",
            "updated_at"
        ]