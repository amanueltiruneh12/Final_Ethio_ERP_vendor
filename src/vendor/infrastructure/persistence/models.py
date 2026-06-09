import uuid

from django.db import models


class PartyModel(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    tenant_id = models.UUIDField()

    party_code = models.CharField(max_length=50)

    party_name = models.CharField(max_length=255)

    party_type = models.CharField(
        max_length=30,
        null=True,
        blank=True
    )

    tin = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    phone = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    email = models.EmailField(
        null=True,
        blank=True
    )

    address = models.TextField(
        null=True,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "parties"

        constraints = [
            models.UniqueConstraint(
                fields=["tenant_id", "party_code"],
                name="uq_party_code_per_tenant"
            )
        ]


class CompanyPartyModel(models.Model):
 
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    company_id = models.UUIDField()

    party = models.ForeignKey(
        PartyModel,
        on_delete=models.CASCADE,
        related_name="company_parties"
)

    is_customer = models.BooleanField(default=False)

    is_vendor = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "company_parties"

        constraints = [
            models.UniqueConstraint(
                fields=["company_id", "party"],
                name="uq_company_party"
            )
        ]


class VendorProfileModel(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    company_party = models.OneToOneField(
        CompanyPartyModel,
        on_delete=models.CASCADE
    )

    service_description = models.TextField(
        null=True,
        blank=True
    )

    uses_withholding_tax = models.BooleanField(
        default=False
    )

    vendor_status = models.CharField(
        max_length=30,
        default="ACTIVE"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = "vendor_profiles"
        app_label = "infrastructure"
      