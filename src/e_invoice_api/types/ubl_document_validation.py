from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Issue", "UblDocumentValidation"]


class Issue(BaseModel):
    message: str

    schematron: str

    type: Literal["error", "warning"]

    flag: Optional[str] = None

    location: Optional[str] = None

    rule_id: Optional[str] = None

    test: Optional[str] = None


class UblDocumentValidation(BaseModel):
    id: str

    file_name: Optional[str] = None

    is_valid: bool

    issues: List[Issue]

    ubl_document: Optional[str] = None
    """
    The UBL document as an XML string, returned whenever it could be generated, also
    when the document is not valid. Only is_valid tells whether it is valid.
    """
