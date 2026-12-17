from __future__ import annotations

import datetime
from typing import Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .currency_code import CurrencyCode
from .document_type import DocumentType
from .document_state import DocumentState
from .document_direction import DocumentDirection
from .unit_of_measure_code import UnitOfMeasureCode
from .payment_detail_create_param import PaymentDetailCreateParam
from .document_attachment_create_param import DocumentAttachmentCreateParam

__all__ = [
    "Allowance",
    "Charge",
    "DocumentCreateParams",
    "Item",
    "ItemAllowance",
    "ItemCharge",
    "ItemItemAttribute",
    "TaxDetail",
]


class DocumentCreateParams(TypedDict, total=False):
    construct_pdf: bool
    """
    If true, generate a constructed PDF from the document and include it both as
    document attachment and embedded in the UBL.
    """

    allowances: Optional[Iterable[Allowance]]

    amount_due: Union[float, str, None]
    """The amount due for payment. Must be positive and rounded to maximum 2 decimals"""

    attachments: Optional[Iterable[DocumentAttachmentCreateParam]]

    billing_address: Optional[str]
    """The billing address (if different from customer address)"""

    billing_address_recipient: Optional[str]
    """The recipient name at the billing address"""

    buyer_reference: Optional[str]
    """
    The buyer reference (BT-10), e.g. a cost centre or accounting reference
    requested by the buyer
    """

    charges: Optional[Iterable[Charge]]

    currency: CurrencyCode
    """Currency of the invoice (ISO 4217 currency code)"""

    customer_address: Optional[str]
    """The address of the customer/buyer"""

    customer_address_recipient: Optional[str]
    """The recipient name at the customer address.

    Also the customer contact name (BT-56) in the UBL.
    """

    customer_company_id: Optional[str]
    """Customer company ID.

    For Belgium this is the CBE number or their EUID (European Unique Identifier)
    number. In the Netherlands this is the KVK number.
    """

    customer_email: Optional[str]
    """The email address of the customer"""

    customer_id: Optional[str]
    """The unique identifier for the customer in your system"""

    customer_name: Optional[str]
    """The company name of the customer/buyer"""

    customer_peppol_id: Optional[str]
    """Customer Peppol ID"""

    customer_phone: Optional[str]
    """The telephone number of the customer contact (BT-57)"""

    customer_tax_id: Optional[str]
    """Customer tax ID.

    For Belgium this is the VAT number. Must include the country prefix
    """

    direction: DocumentDirection
    """The direction of the document: INBOUND (purchases) or OUTBOUND (sales)"""

    document_type: DocumentType
    """The type of document: INVOICE, CREDIT_NOTE, or DEBIT_NOTE"""

    due_date: Annotated[Union[str, datetime.date, None], PropertyInfo(format="iso8601")]
    """The date when payment is due"""

    invoice_date: Annotated[Union[str, datetime.date, None], PropertyInfo(format="iso8601")]
    """The date when the invoice was issued"""

    invoice_id: Optional[str]
    """The unique invoice identifier/number"""

    invoice_total: Union[float, str, None]
    """
    The total amount of the invoice including tax (invoice_total = subtotal +
    total_tax + total_discount). Must be positive and rounded to maximum 2 decimals
    """

    items: Iterable[Item]
    """At least one line item is required"""

    note: Optional[str]
    """Additional notes or comments for the invoice"""

    payment_details: Optional[Iterable[PaymentDetailCreateParam]]

    payment_term: Optional[str]
    """The payment terms (e.g., 'Net 30', 'Due on receipt', '2/10 Net 30')"""

    preceding_invoice_date: Annotated[Union[str, datetime.date, None], PropertyInfo(format="iso8601")]
    """The preceding invoice issue date (BT-26)"""

    preceding_invoice_id: Optional[str]
    """
    The preceding invoice reference (BT-25): the number of the invoice this document
    corrects, for example the invoice a credit note credits
    """

    previous_unpaid_balance: Union[float, str, None]
    """The previous unpaid balance from prior invoices, if any.

    Must be positive and rounded to maximum 2 decimals
    """

    purchase_order: Optional[str]
    """The purchase order reference number (BT-13)"""

    remittance_address: Optional[str]
    """The address where payment should be sent or remitted to"""

    remittance_address_recipient: Optional[str]
    """The recipient name at the remittance address"""

    rounding_amount: Union[float, str, None]
    """
    The amount added to the invoice total to round the amount for payment (BT-114),
    for example to whole kronor (amount_due = invoice_total + rounding_amount when
    nothing is prepaid). Can be negative. Between -5.00 and 5.00, rounded to maximum
    2 decimals
    """

    sales_order: Optional[str]
    """The sales order reference (BT-14) assigned by the seller"""

    service_address: Optional[str]
    """The address where services were performed or goods were delivered"""

    service_address_recipient: Optional[str]
    """The recipient name at the service address"""

    service_end_date: Annotated[Union[str, datetime.date, None], PropertyInfo(format="iso8601")]
    """The end date of the service period or delivery period"""

    service_start_date: Annotated[Union[str, datetime.date, None], PropertyInfo(format="iso8601")]
    """The start date of the service period or delivery period"""

    shipping_address: Optional[str]
    """The shipping/delivery address"""

    shipping_address_recipient: Optional[str]
    """The name of the deliver-to party (BT-70)"""

    state: DocumentState
    """The current state of the document: DRAFT, TRANSIT, FAILED, SENT, or RECEIVED"""

    subtotal: Union[float, str, None]
    """The taxable base of the invoice.

    Should be the sum of all line items - allowances (for example commercial
    discounts) + charges with impact on VAT. Must be positive and rounded to maximum
    2 decimals
    """

    tax_code: Literal["AE", "E", "S", "Z", "G", "O", "K", "L", "M", "B"]
    """
    Tax category code of the invoice (e.g., S for standard rate, Z for zero rate, E
    for exempt)
    """

    tax_currency: Optional[str]
    """
    The VAT accounting currency (BT-6, ISO 4217 currency code), when VAT is
    accounted in a currency other than the invoice currency. Must differ from
    currency and requires total_tax_in_tax_currency
    """

    tax_details: Optional[Iterable[TaxDetail]]

    total_discount: Union[float, str, None]
    """
    The net financial discount/charge of the invoice (non-VAT charges minus non-VAT
    allowances). Can be positive (net charge), negative (net discount), or zero.
    Must be rounded to maximum 2 decimals
    """

    total_tax: Union[float, str, None]
    """The total tax amount of the invoice.

    Must be positive and rounded to maximum 2 decimals
    """

    total_tax_in_tax_currency: Union[float, str, None]
    """The total VAT amount in the VAT accounting currency tax_currency (BT-111).

    Does not add to invoice_total. Requires tax_currency. Rounded to maximum 2
    decimals
    """

    vatex: Optional[
        Literal[
            "VATEX-EU-79-C",
            "VATEX-EU-132",
            "VATEX-EU-132-1A",
            "VATEX-EU-132-1B",
            "VATEX-EU-132-1C",
            "VATEX-EU-132-1D",
            "VATEX-EU-132-1E",
            "VATEX-EU-132-1F",
            "VATEX-EU-132-1G",
            "VATEX-EU-132-1H",
            "VATEX-EU-132-1I",
            "VATEX-EU-132-1J",
            "VATEX-EU-132-1K",
            "VATEX-EU-132-1L",
            "VATEX-EU-132-1M",
            "VATEX-EU-132-1N",
            "VATEX-EU-132-1O",
            "VATEX-EU-132-1P",
            "VATEX-EU-132-1Q",
            "VATEX-EU-135-1",
            "VATEX-EU-143",
            "VATEX-EU-143-1A",
            "VATEX-EU-143-1B",
            "VATEX-EU-143-1C",
            "VATEX-EU-143-1D",
            "VATEX-EU-143-1E",
            "VATEX-EU-143-1F",
            "VATEX-EU-143-1FA",
            "VATEX-EU-143-1G",
            "VATEX-EU-143-1H",
            "VATEX-EU-143-1I",
            "VATEX-EU-143-1J",
            "VATEX-EU-143-1K",
            "VATEX-EU-143-1L",
            "VATEX-EU-144",
            "VATEX-EU-146-1E",
            "VATEX-EU-148",
            "VATEX-EU-148-A",
            "VATEX-EU-148-B",
            "VATEX-EU-148-C",
            "VATEX-EU-148-D",
            "VATEX-EU-148-E",
            "VATEX-EU-148-F",
            "VATEX-EU-148-G",
            "VATEX-EU-151",
            "VATEX-EU-151-1A",
            "VATEX-EU-151-1AA",
            "VATEX-EU-151-1B",
            "VATEX-EU-151-1C",
            "VATEX-EU-151-1D",
            "VATEX-EU-151-1E",
            "VATEX-EU-153",
            "VATEX-EU-159",
            "VATEX-EU-309",
            "VATEX-EU-AE",
            "VATEX-EU-D",
            "VATEX-EU-F",
            "VATEX-EU-G",
            "VATEX-EU-I",
            "VATEX-EU-IC",
            "VATEX-EU-O",
            "VATEX-EU-J",
            "VATEX-FR-298SEXDECIESA",
            "VATEX-FR-AE",
            "VATEX-FR-CGI261-1",
            "VATEX-FR-CGI261-2",
            "VATEX-FR-CGI261-3",
            "VATEX-FR-CGI261-4",
            "VATEX-FR-CGI261-5",
            "VATEX-FR-CGI261-7",
            "VATEX-FR-CGI261-8",
            "VATEX-FR-CGI261A",
            "VATEX-FR-CGI261B",
            "VATEX-FR-CGI261C-1",
            "VATEX-FR-CGI261C-2",
            "VATEX-FR-CGI261C-3",
            "VATEX-FR-CGI261D-1",
            "VATEX-FR-CGI261D-1BIS",
            "VATEX-FR-CGI261D-2",
            "VATEX-FR-CGI261D-3",
            "VATEX-FR-CGI261D-4",
            "VATEX-FR-CGI261E-1",
            "VATEX-FR-CGI261E-2",
            "VATEX-FR-CGI275",
            "VATEX-FR-CGI277A",
            "VATEX-FR-CGI295",
            "VATEX-FR-FRANCHISE",
            "VATEX-FR-CNWVAT",
        ]
    ]
    """VAT exemption reason code (BT-121), from the VATEX code list.

    An exemption reason (vatex or vatex_note) is required for tax_code E, AE, K, G
    and O, and not allowed for S, Z, L and M
    """

    vatex_note: Optional[str]
    """VAT exemption reason text (BT-120).

    An exemption reason (vatex or vatex_note) is required for tax_code E, AE, K, G
    and O, and not allowed for S, Z, L and M
    """

    vendor_address: Optional[str]
    """The address of the vendor/seller"""

    vendor_address_recipient: Optional[str]
    """The recipient name at the vendor address.

    Also the vendor contact name (BT-41) in the UBL, required when vendor and
    customer are both in Germany (DE-R-005).
    """

    vendor_company_id: Optional[str]
    """Vendor company ID.

    For Belgium this is the CBE number or their EUID (European Unique Identifier)
    number. In the Netherlands this is the KVK number.
    """

    vendor_email: Optional[str]
    """The email address of the vendor"""

    vendor_name: Optional[str]
    """The name of the vendor/seller/supplier"""

    vendor_phone: Optional[str]
    """The telephone number of the vendor contact (BT-42).

    Required when vendor and customer are both in Germany (DE-R-006); it must then
    hold at least 3 digits (DE-R-027, a warning).
    """

    vendor_tax_id: Optional[str]
    """Vendor tax ID.

    For Belgium this is the VAT number. Must include the country prefix
    """


class Allowance(TypedDict, total=False):
    """An allowance is a discount for example for early payment, volume discount, etc."""

    amount: Union[float, str, None]
    """The allowance amount, without VAT. Must be rounded to maximum 2 decimals"""

    base_amount: Union[float, str, None]
    """
    The base amount that may be used, in conjunction with the allowance percentage,
    to calculate the allowance amount. Must be rounded to maximum 2 decimals
    """

    multiplier_factor: Union[float, str, None]
    """
    The percentage that may be used, in conjunction with the allowance base amount,
    to calculate the allowance amount. To state 20%, use value 20. Must be rounded
    to maximum 2 decimals
    """

    reason: Optional[str]
    """The reason for the allowance"""

    reason_code: Optional[
        Literal[
            "41",
            "42",
            "60",
            "62",
            "63",
            "64",
            "65",
            "66",
            "67",
            "68",
            "70",
            "71",
            "88",
            "95",
            "100",
            "102",
            "103",
            "104",
            "105",
        ]
    ]
    """Allowance reason codes for invoice discounts and charges"""

    tax_code: Literal["AE", "E", "S", "Z", "G", "O", "K", "L", "M", "B"]
    """The VAT category code that applies to the allowance"""

    tax_rate: Union[float, str, None]
    """The VAT rate, represented as percentage that applies to the allowance.

    Must be rounded to maximum 2 decimals
    """


class Charge(TypedDict, total=False):
    """A charge is an additional fee for example for late payment, late delivery, etc."""

    amount: Union[float, str, None]
    """The charge amount, without VAT. Must be rounded to maximum 2 decimals"""

    base_amount: Union[float, str, None]
    """
    The base amount that may be used, in conjunction with the charge percentage, to
    calculate the charge amount. Must be rounded to maximum 2 decimals
    """

    multiplier_factor: Union[float, str, None]
    """
    The percentage that may be used, in conjunction with the charge base amount, to
    calculate the charge amount. To state 20%, use value 20
    """

    reason: Optional[str]
    """The reason for the charge"""

    reason_code: Optional[
        Literal[
            "AA",
            "AAA",
            "AAC",
            "AAD",
            "AAE",
            "AAF",
            "AAH",
            "AAI",
            "AAS",
            "AAT",
            "AAV",
            "AAY",
            "AAZ",
            "ABA",
            "ABB",
            "ABC",
            "ABD",
            "ABF",
            "ABK",
            "ABL",
            "ABN",
            "ABR",
            "ABS",
            "ABT",
            "ABU",
            "ACF",
            "ACG",
            "ACH",
            "ACI",
            "ACJ",
            "ACK",
            "ACL",
            "ACM",
            "ACS",
            "ADC",
            "ADE",
            "ADJ",
            "ADK",
            "ADL",
            "ADM",
            "ADN",
            "ADO",
            "ADP",
            "ADQ",
            "ADR",
            "ADT",
            "ADW",
            "ADY",
            "ADZ",
            "AEA",
            "AEB",
            "AEC",
            "AED",
            "AEF",
            "AEH",
            "AEI",
            "AEJ",
            "AEK",
            "AEL",
            "AEM",
            "AEN",
            "AEO",
            "AEP",
            "AES",
            "AET",
            "AEU",
            "AEV",
            "AEW",
            "AEX",
            "AEY",
            "AEZ",
            "AJ",
            "AU",
            "CA",
            "CAB",
            "CAD",
            "CAE",
            "CAF",
            "CAI",
            "CAJ",
            "CAK",
            "CAL",
            "CAM",
            "CAN",
            "CAO",
            "CAP",
            "CAQ",
            "CAR",
            "CAS",
            "CAT",
            "CAU",
            "CAV",
            "CAW",
            "CAX",
            "CAY",
            "CAZ",
            "CD",
            "CG",
            "CS",
            "CT",
            "DAB",
            "DAC",
            "DAD",
            "DAF",
            "DAG",
            "DAH",
            "DAI",
            "DAJ",
            "DAK",
            "DAL",
            "DAM",
            "DAN",
            "DAO",
            "DAP",
            "DAQ",
            "DL",
            "EG",
            "EP",
            "ER",
            "FAA",
            "FAB",
            "FAC",
            "FC",
            "FH",
            "FI",
            "GAA",
            "HAA",
            "HD",
            "HH",
            "IAA",
            "IAB",
            "ID",
            "IF",
            "IR",
            "IS",
            "KO",
            "L1",
            "LA",
            "LAA",
            "LAB",
            "LF",
            "MAE",
            "MI",
            "ML",
            "NAA",
            "OA",
            "PA",
            "PAA",
            "PC",
            "PL",
            "PRV",
            "RAB",
            "RAC",
            "RAD",
            "RAF",
            "RE",
            "RF",
            "RH",
            "RV",
            "SA",
            "SAA",
            "SAD",
            "SAE",
            "SAI",
            "SG",
            "SH",
            "SM",
            "SU",
            "TAB",
            "TAC",
            "TT",
            "TV",
            "V1",
            "V2",
            "WH",
            "XAA",
            "YY",
            "ZZZ",
        ]
    ]
    """Charge reason codes for invoice charges and fees"""

    tax_code: Optional[Literal["AE", "E", "S", "Z", "G", "O", "K", "L", "M", "B"]]
    """Duty or tax or fee category codes (Subset of UNCL5305)

    Agency: UN/CEFACT Version: D.16B Subset: OpenPEPPOL
    """

    tax_rate: Union[float, str, None]
    """The VAT rate, represented as percentage that applies to the charge"""


class ItemAllowance(TypedDict, total=False):
    """An allowance is a discount for example for early payment, volume discount, etc."""

    amount: Union[float, str, None]
    """The allowance amount, without VAT. Must be rounded to maximum 2 decimals"""

    base_amount: Union[float, str, None]
    """
    The base amount that may be used, in conjunction with the allowance percentage,
    to calculate the allowance amount. Must be rounded to maximum 2 decimals
    """

    multiplier_factor: Union[float, str, None]
    """
    The percentage that may be used, in conjunction with the allowance base amount,
    to calculate the allowance amount. To state 20%, use value 20. Must be rounded
    to maximum 2 decimals
    """

    reason: Optional[str]
    """The reason for the allowance"""

    reason_code: Optional[
        Literal[
            "41",
            "42",
            "60",
            "62",
            "63",
            "64",
            "65",
            "66",
            "67",
            "68",
            "70",
            "71",
            "88",
            "95",
            "100",
            "102",
            "103",
            "104",
            "105",
        ]
    ]
    """Allowance reason codes for invoice discounts and charges"""

    tax_code: Literal["AE", "E", "S", "Z", "G", "O", "K", "L", "M", "B"]
    """The VAT category code that applies to the allowance"""

    tax_rate: Union[float, str, None]
    """The VAT rate, represented as percentage that applies to the allowance.

    Must be rounded to maximum 2 decimals
    """


class ItemCharge(TypedDict, total=False):
    """A charge is an additional fee for example for late payment, late delivery, etc."""

    amount: Union[float, str, None]
    """The charge amount, without VAT. Must be rounded to maximum 2 decimals"""

    base_amount: Union[float, str, None]
    """
    The base amount that may be used, in conjunction with the charge percentage, to
    calculate the charge amount. Must be rounded to maximum 2 decimals
    """

    multiplier_factor: Union[float, str, None]
    """
    The percentage that may be used, in conjunction with the charge base amount, to
    calculate the charge amount. To state 20%, use value 20
    """

    reason: Optional[str]
    """The reason for the charge"""

    reason_code: Optional[
        Literal[
            "AA",
            "AAA",
            "AAC",
            "AAD",
            "AAE",
            "AAF",
            "AAH",
            "AAI",
            "AAS",
            "AAT",
            "AAV",
            "AAY",
            "AAZ",
            "ABA",
            "ABB",
            "ABC",
            "ABD",
            "ABF",
            "ABK",
            "ABL",
            "ABN",
            "ABR",
            "ABS",
            "ABT",
            "ABU",
            "ACF",
            "ACG",
            "ACH",
            "ACI",
            "ACJ",
            "ACK",
            "ACL",
            "ACM",
            "ACS",
            "ADC",
            "ADE",
            "ADJ",
            "ADK",
            "ADL",
            "ADM",
            "ADN",
            "ADO",
            "ADP",
            "ADQ",
            "ADR",
            "ADT",
            "ADW",
            "ADY",
            "ADZ",
            "AEA",
            "AEB",
            "AEC",
            "AED",
            "AEF",
            "AEH",
            "AEI",
            "AEJ",
            "AEK",
            "AEL",
            "AEM",
            "AEN",
            "AEO",
            "AEP",
            "AES",
            "AET",
            "AEU",
            "AEV",
            "AEW",
            "AEX",
            "AEY",
            "AEZ",
            "AJ",
            "AU",
            "CA",
            "CAB",
            "CAD",
            "CAE",
            "CAF",
            "CAI",
            "CAJ",
            "CAK",
            "CAL",
            "CAM",
            "CAN",
            "CAO",
            "CAP",
            "CAQ",
            "CAR",
            "CAS",
            "CAT",
            "CAU",
            "CAV",
            "CAW",
            "CAX",
            "CAY",
            "CAZ",
            "CD",
            "CG",
            "CS",
            "CT",
            "DAB",
            "DAC",
            "DAD",
            "DAF",
            "DAG",
            "DAH",
            "DAI",
            "DAJ",
            "DAK",
            "DAL",
            "DAM",
            "DAN",
            "DAO",
            "DAP",
            "DAQ",
            "DL",
            "EG",
            "EP",
            "ER",
            "FAA",
            "FAB",
            "FAC",
            "FC",
            "FH",
            "FI",
            "GAA",
            "HAA",
            "HD",
            "HH",
            "IAA",
            "IAB",
            "ID",
            "IF",
            "IR",
            "IS",
            "KO",
            "L1",
            "LA",
            "LAA",
            "LAB",
            "LF",
            "MAE",
            "MI",
            "ML",
            "NAA",
            "OA",
            "PA",
            "PAA",
            "PC",
            "PL",
            "PRV",
            "RAB",
            "RAC",
            "RAD",
            "RAF",
            "RE",
            "RF",
            "RH",
            "RV",
            "SA",
            "SAA",
            "SAD",
            "SAE",
            "SAI",
            "SG",
            "SH",
            "SM",
            "SU",
            "TAB",
            "TAC",
            "TT",
            "TV",
            "V1",
            "V2",
            "WH",
            "XAA",
            "YY",
            "ZZZ",
        ]
    ]
    """Charge reason codes for invoice charges and fees"""

    tax_code: Optional[Literal["AE", "E", "S", "Z", "G", "O", "K", "L", "M", "B"]]
    """Duty or tax or fee category codes (Subset of UNCL5305)

    Agency: UN/CEFACT Version: D.16B Subset: OpenPEPPOL
    """

    tax_rate: Union[float, str, None]
    """The VAT rate, represented as percentage that applies to the charge"""


class ItemItemAttribute(TypedDict, total=False):
    """
    An item-level attribute (BG-32 / BT-160 + BT-161) from cac:AdditionalItemProperty.
    """

    name: Required[str]
    """Attribute name (BT-160)."""

    value: Optional[str]
    """Attribute value (BT-161)."""


class Item(TypedDict, total=False):
    allowances: Optional[Iterable[ItemAllowance]]
    """The allowances of the line item."""

    amount: Union[float, str, None]
    """
    The invoice line net amount (BT-131), exclusive of VAT, inclusive of line level
    allowances and charges. Calculated as: ((unit_price / price_base_quantity) \\**
    quantity) - allowances + charges. Must be rounded to maximum 2 decimals. Can be
    negative for credit notes or corrections.
    """

    charges: Optional[Iterable[ItemCharge]]
    """The charges of the line item."""

    date: Annotated[Union[str, datetime.date, None], PropertyInfo(format="iso8601")]

    description: Optional[str]
    """The description of the line item (BT-154).

    Doubles as the item name when `name` is omitted, so a posted line item needs a
    `name` or a `description`. On a received document it holds the item description,
    or the item name (BT-153) when the document has no item description; CII
    documents with both combine them as `name: description`.
    """

    item_attributes: Optional[Iterable[ItemItemAttribute]]
    """Item-level attributes (BG-32) from cac:AdditionalItemProperty."""

    name: Optional[str]
    """The item name (BT-153), for example the product name.

    Written to cac:Item/cbc:Name. When omitted or blank, `description` (BT-154) is
    used as the item name. A posted line item needs a `name` or a `description`; a
    line item with neither is rejected with 422.
    """

    price_base_quantity: Union[float, str]
    """The item price base quantity (BT-149).

    The number of item units to which the unit price applies, for example 100 when
    the unit price is a price for each 100 units. Must be greater than 0. Defaults
    to 1.
    """

    product_code: Optional[str]
    """The product code of the line item."""

    quantity: Union[float, str, None]
    """The quantity of items (goods or services) that is the subject of the line item.

    Must be rounded to maximum 4 decimals. Can be negative for credit notes or
    corrections.
    """

    tax: Union[float, str, None]
    """The total VAT amount for the line item.

    Must be rounded to maximum 2 decimals. Can be negative for credit notes or
    corrections.
    """

    tax_rate: Union[float, str, None]
    """The VAT rate of the line item expressed as percentage with 2 decimals"""

    unit: Optional[UnitOfMeasureCode]
    """Unit of Measure Codes from UNECERec20 used in Peppol BIS Billing 3.0."""

    unit_price: Union[float, str, None]
    """The item net price (BT-146).

    The price of an item, exclusive of VAT, after subtracting item price discount.
    Must be rounded to maximum 4 decimals
    """


class TaxDetail(TypedDict, total=False):
    amount: Union[float, str, None]
    """The tax amount for this tax category. Must be rounded to maximum 2 decimals"""

    rate: Optional[str]
    """The tax rate as a percentage (e.g., '21.00', '6.00', '0.00')"""
