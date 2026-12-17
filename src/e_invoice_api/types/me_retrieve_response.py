from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["MeRetrieveResponse"]


class MeRetrieveResponse(BaseModel):
    name: str

    bcc_recipient_email: Optional[str] = None
    """BCC recipient email to deliver documents"""

    company_address: Optional[str] = None
    """Address of the company. Must be in the form of `Street Name Street Number`"""

    company_city: Optional[str] = None
    """City of the company"""

    company_country: Optional[str] = None
    """Country of the company"""

    company_email: Optional[str] = None
    """Email of the company"""

    company_name: Optional[str] = None
    """Name of the company.

    Must include the company type. For example: `BV`, `NV`, `CVBA`, `VOF`
    """

    company_number: Optional[str] = None
    """Company number.

    For Belgium this is the CBE number or their EUID (European Unique Identifier)
    number
    """

    company_tax_id: Optional[str] = None
    """Company tax ID (VAT number), including the country prefix.

    Stored in compact form: uppercased with separators removed, e.g. `BE0123456789`.
    """

    company_zip: Optional[str] = None
    """Zip code of the company"""

    credit_balance: Optional[int] = None
    """Credit balance of the tenant"""

    description: Optional[str] = None

    ibans: Optional[List[str]] = None
    """IBANs of the tenant"""

    peppol_ids: Optional[List[str]] = None
    """Peppol IDs of the tenant"""

    plan: Optional[Literal["starter", "pro", "enterprise"]] = None
    """Plan of the tenant"""

    smp_registration: Optional[bool] = None
    """Legacy field.

    Does not show whether a Peppol ID is published: it is usually `false`, also for
    a tenant whose Peppol IDs are published.
    """

    smp_registration_date: Optional[datetime] = None
    """Legacy field. Does not show whether or when a Peppol ID was published."""
