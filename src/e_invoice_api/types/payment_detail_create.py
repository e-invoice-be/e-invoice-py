from typing import Optional

from .._models import BaseModel

__all__ = ["PaymentDetailCreate"]


class PaymentDetailCreate(BaseModel):
    bank_account_number: Optional[str] = None
    """Bank account number (for non-IBAN accounts).

    With `swift` `SE:BANKGIRO` or `SE:PLUSGIRO`, the bankgiro or plusgiro number,
    with `iban` left empty; spaces and hyphens are removed.
    """

    iban: Optional[str] = None
    """International Bank Account Number for payment transfers"""

    payment_reference: Optional[str] = None
    """
    Structured payment reference or communication (e.g., structured communication
    for Belgian bank transfers)
    """

    swift: Optional[str] = None
    """
    The payment service provider identifier (BT-86): the BIC of the payee's bank, or
    `SE:BANKGIRO` / `SE:PLUSGIRO` when `bank_account_number` is a Swedish bankgiro
    or plusgiro number.
    """
