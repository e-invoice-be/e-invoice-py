from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["PaymentDetailCreateParam"]


class PaymentDetailCreateParam(TypedDict, total=False):
    bank_account_number: Optional[str]
    """Bank account number (for non-IBAN accounts).

    With `swift` `SE:BANKGIRO` or `SE:PLUSGIRO`, the bankgiro or plusgiro number,
    with `iban` left empty; spaces and hyphens are removed.
    """

    iban: Optional[str]
    """International Bank Account Number for payment transfers"""

    payment_reference: Optional[str]
    """
    Structured payment reference or communication (e.g., structured communication
    for Belgian bank transfers)
    """

    swift: Optional[str]
    """
    The payment service provider identifier (BT-86): the BIC of the payee's bank, or
    `SE:BANKGIRO` / `SE:PLUSGIRO` when `bank_account_number` is a Swedish bankgiro
    or plusgiro number.
    """
