from typing import Dict, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .lookup_error_code import LookupErrorCode

__all__ = ["Certificate"]


class Certificate(BaseModel):
    """Certificate information for a Peppol endpoint."""

    status: str
    """Status of the certificate validation: 'success', 'error', or 'pending'"""

    details: Optional[Dict[str, object]] = None
    """Details about the certificate including subject, issuer, validity dates, etc."""

    error: Optional[str] = None
    """Error message if certificate validation failed"""

    error_code: Optional[LookupErrorCode] = FieldInfo(alias="errorCode", default=None)
    """Stable code of the failure, set whenever `error` is set"""
