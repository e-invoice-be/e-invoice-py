from __future__ import annotations

from typing import Union, Mapping, Iterable, Optional, cast
from datetime import date
from typing_extensions import Literal

import httpx

from .ubl import (
    UblResource,
    AsyncUblResource,
    UblResourceWithRawResponse,
    AsyncUblResourceWithRawResponse,
    UblResourceWithStreamingResponse,
    AsyncUblResourceWithStreamingResponse,
)
from ...types import (
    CurrencyCode,
    DocumentType,
    DocumentState,
    DocumentDirection,
    document_send_params,
    document_create_params,
    document_create_from_pdf_params,
)
from ..._files import deepcopy_with_paths
from ..._types import Body, Omit, Query, Headers, NotGiven, FileTypes, omit, not_given
from ..._utils import extract_files, path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .attachments import (
    AttachmentsResource,
    AsyncAttachmentsResource,
    AttachmentsResourceWithRawResponse,
    AsyncAttachmentsResourceWithRawResponse,
    AttachmentsResourceWithStreamingResponse,
    AsyncAttachmentsResourceWithStreamingResponse,
)
from ..._base_client import make_request_options
from ...types.document_response import DocumentResponse
from ...types.document_timeline import DocumentTimeline
from ...types.document_lifecycle import DocumentLifecycle
from ...types.ubl_document_validation import UblDocumentValidation
from ...types.document_delete_response import DocumentDeleteResponse
from ...types.payment_detail_create_param import PaymentDetailCreateParam
from ...types.document_attachment_create_param import DocumentAttachmentCreateParam
from ...types.document_create_from_pdf_response import DocumentCreateFromPdfResponse

__all__ = ["AsyncDocumentsResource", "DocumentsResource"]


class DocumentsResource(SyncAPIResource):
    @cached_property
    def attachments(self) -> AttachmentsResource:
        return AttachmentsResource(self._client)

    @cached_property
    def ubl(self) -> UblResource:
        return UblResource(self._client)

    @cached_property
    def with_raw_response(self) -> DocumentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/e-invoice-be/e-invoice-py#accessing-raw-response-data-eg-headers
        """
        return DocumentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DocumentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/e-invoice-be/e-invoice-py#with_streaming_response
        """
        return DocumentsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        construct_pdf: bool | Omit = omit,
        allowances: Optional[Iterable[document_create_params.Allowance]] | Omit = omit,
        amount_due: Union[float, str, None] | Omit = omit,
        attachments: Optional[Iterable[DocumentAttachmentCreateParam]] | Omit = omit,
        billing_address: Optional[str] | Omit = omit,
        billing_address_recipient: Optional[str] | Omit = omit,
        buyer_reference: Optional[str] | Omit = omit,
        charges: Optional[Iterable[document_create_params.Charge]] | Omit = omit,
        currency: CurrencyCode | Omit = omit,
        customer_address: Optional[str] | Omit = omit,
        customer_address_recipient: Optional[str] | Omit = omit,
        customer_company_id: Optional[str] | Omit = omit,
        customer_email: Optional[str] | Omit = omit,
        customer_id: Optional[str] | Omit = omit,
        customer_name: Optional[str] | Omit = omit,
        customer_peppol_id: Optional[str] | Omit = omit,
        customer_phone: Optional[str] | Omit = omit,
        customer_tax_id: Optional[str] | Omit = omit,
        direction: DocumentDirection | Omit = omit,
        document_type: DocumentType | Omit = omit,
        due_date: Union[str, date, None] | Omit = omit,
        invoice_date: Union[str, date, None] | Omit = omit,
        invoice_id: Optional[str] | Omit = omit,
        invoice_total: Union[float, str, None] | Omit = omit,
        items: Iterable[document_create_params.Item] | Omit = omit,
        note: Optional[str] | Omit = omit,
        payment_details: Optional[Iterable[PaymentDetailCreateParam]] | Omit = omit,
        payment_term: Optional[str] | Omit = omit,
        preceding_invoice_date: Union[str, date, None] | Omit = omit,
        preceding_invoice_id: Optional[str] | Omit = omit,
        previous_unpaid_balance: Union[float, str, None] | Omit = omit,
        purchase_order: Optional[str] | Omit = omit,
        remittance_address: Optional[str] | Omit = omit,
        remittance_address_recipient: Optional[str] | Omit = omit,
        rounding_amount: Union[float, str, None] | Omit = omit,
        sales_order: Optional[str] | Omit = omit,
        service_address: Optional[str] | Omit = omit,
        service_address_recipient: Optional[str] | Omit = omit,
        service_end_date: Union[str, date, None] | Omit = omit,
        service_start_date: Union[str, date, None] | Omit = omit,
        shipping_address: Optional[str] | Omit = omit,
        shipping_address_recipient: Optional[str] | Omit = omit,
        state: DocumentState | Omit = omit,
        subtotal: Union[float, str, None] | Omit = omit,
        tax_code: Literal["AE", "E", "S", "Z", "G", "O", "K", "L", "M", "B"] | Omit = omit,
        tax_currency: Optional[str] | Omit = omit,
        tax_details: Optional[Iterable[document_create_params.TaxDetail]] | Omit = omit,
        total_discount: Union[float, str, None] | Omit = omit,
        total_tax: Union[float, str, None] | Omit = omit,
        total_tax_in_tax_currency: Union[float, str, None] | Omit = omit,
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
        | Omit = omit,
        vatex_note: Optional[str] | Omit = omit,
        vendor_address: Optional[str] | Omit = omit,
        vendor_address_recipient: Optional[str] | Omit = omit,
        vendor_company_id: Optional[str] | Omit = omit,
        vendor_email: Optional[str] | Omit = omit,
        vendor_name: Optional[str] | Omit = omit,
        vendor_phone: Optional[str] | Omit = omit,
        vendor_tax_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentResponse:
        """
        Create a new invoice or credit note

        Args:
          construct_pdf: If true, generate a constructed PDF from the document and include it both as
              document attachment and embedded in the UBL.

          amount_due: The amount due for payment. Must be positive and rounded to maximum 2 decimals

          billing_address: The billing address (if different from customer address)

          billing_address_recipient: The recipient name at the billing address

          buyer_reference: The buyer reference (BT-10), e.g. a cost centre or accounting reference
              requested by the buyer

          currency: Currency of the invoice (ISO 4217 currency code)

          customer_address: The address of the customer/buyer

          customer_address_recipient: The recipient name at the customer address. Also the customer contact name
              (BT-56) in the UBL.

          customer_company_id: Customer company ID. For Belgium this is the CBE number or their EUID (European
              Unique Identifier) number. In the Netherlands this is the KVK number.

          customer_email: The email address of the customer

          customer_id: The unique identifier for the customer in your system

          customer_name: The company name of the customer/buyer

          customer_peppol_id: Customer Peppol ID

          customer_phone: The telephone number of the customer contact (BT-57)

          customer_tax_id: Customer tax ID. For Belgium this is the VAT number. Must include the country
              prefix

          direction: The direction of the document: INBOUND (purchases) or OUTBOUND (sales)

          document_type: The type of document: INVOICE, CREDIT_NOTE, or DEBIT_NOTE

          due_date: The date when payment is due

          invoice_date: The date when the invoice was issued

          invoice_id: The unique invoice identifier/number

          invoice_total: The total amount of the invoice including tax (invoice_total = subtotal +
              total_tax + total_discount). Must be positive and rounded to maximum 2 decimals

          items: At least one line item is required

          note: Additional notes or comments for the invoice

          payment_term: The payment terms (e.g., 'Net 30', 'Due on receipt', '2/10 Net 30')

          preceding_invoice_date: The preceding invoice issue date (BT-26)

          preceding_invoice_id: The preceding invoice reference (BT-25): the number of the invoice this document
              corrects, for example the invoice a credit note credits

          previous_unpaid_balance: The previous unpaid balance from prior invoices, if any. Must be positive and
              rounded to maximum 2 decimals

          purchase_order: The purchase order reference number (BT-13)

          remittance_address: The address where payment should be sent or remitted to

          remittance_address_recipient: The recipient name at the remittance address

          rounding_amount: The amount added to the invoice total to round the amount for payment (BT-114),
              for example to whole kronor (amount_due = invoice_total + rounding_amount when
              nothing is prepaid). Can be negative. Between -5.00 and 5.00, rounded to maximum
              2 decimals

          sales_order: The sales order reference (BT-14) assigned by the seller

          service_address: The address where services were performed or goods were delivered

          service_address_recipient: The recipient name at the service address

          service_end_date: The end date of the service period or delivery period

          service_start_date: The start date of the service period or delivery period

          shipping_address: The shipping/delivery address

          shipping_address_recipient: The name of the deliver-to party (BT-70)

          state: The current state of the document: DRAFT, TRANSIT, FAILED, SENT, or RECEIVED

          subtotal: The taxable base of the invoice. Should be the sum of all line items -
              allowances (for example commercial discounts) + charges with impact on VAT. Must
              be positive and rounded to maximum 2 decimals

          tax_code: Tax category code of the invoice (e.g., S for standard rate, Z for zero rate, E
              for exempt)

          tax_currency: The VAT accounting currency (BT-6, ISO 4217 currency code), when VAT is
              accounted in a currency other than the invoice currency. Must differ from
              currency and requires total_tax_in_tax_currency

          total_discount: The net financial discount/charge of the invoice (non-VAT charges minus non-VAT
              allowances). Can be positive (net charge), negative (net discount), or zero.
              Must be rounded to maximum 2 decimals

          total_tax: The total tax amount of the invoice. Must be positive and rounded to maximum 2
              decimals

          total_tax_in_tax_currency: The total VAT amount in the VAT accounting currency tax_currency (BT-111). Does
              not add to invoice_total. Requires tax_currency. Rounded to maximum 2 decimals

          vatex: VAT exemption reason code (BT-121), from the VATEX code list. An exemption
              reason (vatex or vatex_note) is required for tax_code E, AE, K, G and O, and not
              allowed for S, Z, L and M

          vatex_note: VAT exemption reason text (BT-120). An exemption reason (vatex or vatex_note) is
              required for tax_code E, AE, K, G and O, and not allowed for S, Z, L and M

          vendor_address: The address of the vendor/seller

          vendor_address_recipient: The recipient name at the vendor address. Also the vendor contact name (BT-41)
              in the UBL, required when vendor and customer are both in Germany (DE-R-005).

          vendor_company_id: Vendor company ID. For Belgium this is the CBE number or their EUID (European
              Unique Identifier) number. In the Netherlands this is the KVK number.

          vendor_email: The email address of the vendor

          vendor_name: The name of the vendor/seller/supplier

          vendor_phone: The telephone number of the vendor contact (BT-42). Required when vendor and
              customer are both in Germany (DE-R-006); it must then hold at least 3 digits
              (DE-R-027, a warning).

          vendor_tax_id: Vendor tax ID. For Belgium this is the VAT number. Must include the country
              prefix

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/documents/",
            body=maybe_transform(
                {
                    "allowances": allowances,
                    "amount_due": amount_due,
                    "attachments": attachments,
                    "billing_address": billing_address,
                    "billing_address_recipient": billing_address_recipient,
                    "buyer_reference": buyer_reference,
                    "charges": charges,
                    "currency": currency,
                    "customer_address": customer_address,
                    "customer_address_recipient": customer_address_recipient,
                    "customer_company_id": customer_company_id,
                    "customer_email": customer_email,
                    "customer_id": customer_id,
                    "customer_name": customer_name,
                    "customer_peppol_id": customer_peppol_id,
                    "customer_phone": customer_phone,
                    "customer_tax_id": customer_tax_id,
                    "direction": direction,
                    "document_type": document_type,
                    "due_date": due_date,
                    "invoice_date": invoice_date,
                    "invoice_id": invoice_id,
                    "invoice_total": invoice_total,
                    "items": items,
                    "note": note,
                    "payment_details": payment_details,
                    "payment_term": payment_term,
                    "preceding_invoice_date": preceding_invoice_date,
                    "preceding_invoice_id": preceding_invoice_id,
                    "previous_unpaid_balance": previous_unpaid_balance,
                    "purchase_order": purchase_order,
                    "remittance_address": remittance_address,
                    "remittance_address_recipient": remittance_address_recipient,
                    "rounding_amount": rounding_amount,
                    "sales_order": sales_order,
                    "service_address": service_address,
                    "service_address_recipient": service_address_recipient,
                    "service_end_date": service_end_date,
                    "service_start_date": service_start_date,
                    "shipping_address": shipping_address,
                    "shipping_address_recipient": shipping_address_recipient,
                    "state": state,
                    "subtotal": subtotal,
                    "tax_code": tax_code,
                    "tax_currency": tax_currency,
                    "tax_details": tax_details,
                    "total_discount": total_discount,
                    "total_tax": total_tax,
                    "total_tax_in_tax_currency": total_tax_in_tax_currency,
                    "vatex": vatex,
                    "vatex_note": vatex_note,
                    "vendor_address": vendor_address,
                    "vendor_address_recipient": vendor_address_recipient,
                    "vendor_company_id": vendor_company_id,
                    "vendor_email": vendor_email,
                    "vendor_name": vendor_name,
                    "vendor_phone": vendor_phone,
                    "vendor_tax_id": vendor_tax_id,
                },
                document_create_params.DocumentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"construct_pdf": construct_pdf}, document_create_params.DocumentCreateParams),
            ),
            cast_to=DocumentResponse,
        )

    def retrieve(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentResponse:
        """
        Get an invoice or credit note by ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return self._get(
            path_template("/api/documents/{document_id}", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentResponse,
        )

    def delete(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentDeleteResponse:
        """
        Delete an invoice or credit note

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return self._delete(
            path_template("/api/documents/{document_id}", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentDeleteResponse,
        )

    def create_from_pdf(
        self,
        *,
        file: FileTypes,
        customer_tax_id: Optional[str] | Omit = omit,
        vendor_tax_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentCreateFromPdfResponse:
        """Create a new invoice or credit note from a PDF file.

        If the 'ubl_document' field
        is set in the response, it indicates that sufficient details were extracted from
        the PDF to automatically generate a valid UBL document ready for sending. If
        'ubl_document' is not set, human intervention may be required to ensure
        compliance.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths({"file": file}, [["file"]])
        files = extract_files(cast(Mapping[str, object], body), paths=[["file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return self._post(
            "/api/documents/pdf",
            body=maybe_transform(body, document_create_from_pdf_params.DocumentCreateFromPdfParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "customer_tax_id": customer_tax_id,
                        "vendor_tax_id": vendor_tax_id,
                    },
                    document_create_from_pdf_params.DocumentCreateFromPdfParams,
                ),
            ),
            cast_to=DocumentCreateFromPdfResponse,
        )

    def retrieve_lifecycle(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentLifecycle:
        """
        Get the lifecycle events stated about an invoice or credit note after creation
        (Peppol Message Level and Invoice Responses, partner status events), oldest
        first. Each event carries a route-agnostic canonical status next to the
        untouched native code of its source; native codes without a canonical
        equivalent have canonical_status null.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return self._get(
            path_template("/api/documents/{document_id}/lifecycle", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentLifecycle,
        )

    def retrieve_timeline(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentTimeline:
        """
        Get the timeline of events for an invoice or credit note, including creation,
        validation, transmission, and delivery events

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return self._get(
            path_template("/api/documents/{document_id}/timeline", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentTimeline,
        )

    def send(
        self,
        document_id: str,
        *,
        email: Optional[str] | Omit = omit,
        receiver_peppol_id: Optional[str] | Omit = omit,
        receiver_peppol_scheme: Optional[str] | Omit = omit,
        sender_peppol_id: Optional[str] | Omit = omit,
        sender_peppol_scheme: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentResponse:
        """Send an invoice or credit note via Peppol.

        By default, the sender and receiver
        Peppol IDs are derived from the company (tax) IDs in the document, regardless of
        whether the document was created from a UBL with a different endpoint ID. To
        explicitly set the sender or receiver Peppol ID, provide them via the query
        parameters (sender_peppol_scheme, sender_peppol_id, receiver_peppol_scheme,
        receiver_peppol_id).

        Args:
          email: Deprecated.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return self._post(
            path_template("/api/documents/{document_id}/send", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "email": email,
                        "receiver_peppol_id": receiver_peppol_id,
                        "receiver_peppol_scheme": receiver_peppol_scheme,
                        "sender_peppol_id": sender_peppol_id,
                        "sender_peppol_scheme": sender_peppol_scheme,
                    },
                    document_send_params.DocumentSendParams,
                ),
            ),
            cast_to=DocumentResponse,
        )

    def validate(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UblDocumentValidation:
        """
        Validate a UBL document according to Peppol BIS Billing 3.0

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return self._post(
            path_template("/api/documents/{document_id}/validate", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UblDocumentValidation,
        )


class AsyncDocumentsResource(AsyncAPIResource):
    @cached_property
    def attachments(self) -> AsyncAttachmentsResource:
        return AsyncAttachmentsResource(self._client)

    @cached_property
    def ubl(self) -> AsyncUblResource:
        return AsyncUblResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncDocumentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/e-invoice-be/e-invoice-py#accessing-raw-response-data-eg-headers
        """
        return AsyncDocumentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDocumentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/e-invoice-be/e-invoice-py#with_streaming_response
        """
        return AsyncDocumentsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        construct_pdf: bool | Omit = omit,
        allowances: Optional[Iterable[document_create_params.Allowance]] | Omit = omit,
        amount_due: Union[float, str, None] | Omit = omit,
        attachments: Optional[Iterable[DocumentAttachmentCreateParam]] | Omit = omit,
        billing_address: Optional[str] | Omit = omit,
        billing_address_recipient: Optional[str] | Omit = omit,
        buyer_reference: Optional[str] | Omit = omit,
        charges: Optional[Iterable[document_create_params.Charge]] | Omit = omit,
        currency: CurrencyCode | Omit = omit,
        customer_address: Optional[str] | Omit = omit,
        customer_address_recipient: Optional[str] | Omit = omit,
        customer_company_id: Optional[str] | Omit = omit,
        customer_email: Optional[str] | Omit = omit,
        customer_id: Optional[str] | Omit = omit,
        customer_name: Optional[str] | Omit = omit,
        customer_peppol_id: Optional[str] | Omit = omit,
        customer_phone: Optional[str] | Omit = omit,
        customer_tax_id: Optional[str] | Omit = omit,
        direction: DocumentDirection | Omit = omit,
        document_type: DocumentType | Omit = omit,
        due_date: Union[str, date, None] | Omit = omit,
        invoice_date: Union[str, date, None] | Omit = omit,
        invoice_id: Optional[str] | Omit = omit,
        invoice_total: Union[float, str, None] | Omit = omit,
        items: Iterable[document_create_params.Item] | Omit = omit,
        note: Optional[str] | Omit = omit,
        payment_details: Optional[Iterable[PaymentDetailCreateParam]] | Omit = omit,
        payment_term: Optional[str] | Omit = omit,
        preceding_invoice_date: Union[str, date, None] | Omit = omit,
        preceding_invoice_id: Optional[str] | Omit = omit,
        previous_unpaid_balance: Union[float, str, None] | Omit = omit,
        purchase_order: Optional[str] | Omit = omit,
        remittance_address: Optional[str] | Omit = omit,
        remittance_address_recipient: Optional[str] | Omit = omit,
        rounding_amount: Union[float, str, None] | Omit = omit,
        sales_order: Optional[str] | Omit = omit,
        service_address: Optional[str] | Omit = omit,
        service_address_recipient: Optional[str] | Omit = omit,
        service_end_date: Union[str, date, None] | Omit = omit,
        service_start_date: Union[str, date, None] | Omit = omit,
        shipping_address: Optional[str] | Omit = omit,
        shipping_address_recipient: Optional[str] | Omit = omit,
        state: DocumentState | Omit = omit,
        subtotal: Union[float, str, None] | Omit = omit,
        tax_code: Literal["AE", "E", "S", "Z", "G", "O", "K", "L", "M", "B"] | Omit = omit,
        tax_currency: Optional[str] | Omit = omit,
        tax_details: Optional[Iterable[document_create_params.TaxDetail]] | Omit = omit,
        total_discount: Union[float, str, None] | Omit = omit,
        total_tax: Union[float, str, None] | Omit = omit,
        total_tax_in_tax_currency: Union[float, str, None] | Omit = omit,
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
        | Omit = omit,
        vatex_note: Optional[str] | Omit = omit,
        vendor_address: Optional[str] | Omit = omit,
        vendor_address_recipient: Optional[str] | Omit = omit,
        vendor_company_id: Optional[str] | Omit = omit,
        vendor_email: Optional[str] | Omit = omit,
        vendor_name: Optional[str] | Omit = omit,
        vendor_phone: Optional[str] | Omit = omit,
        vendor_tax_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentResponse:
        """
        Create a new invoice or credit note

        Args:
          construct_pdf: If true, generate a constructed PDF from the document and include it both as
              document attachment and embedded in the UBL.

          amount_due: The amount due for payment. Must be positive and rounded to maximum 2 decimals

          billing_address: The billing address (if different from customer address)

          billing_address_recipient: The recipient name at the billing address

          buyer_reference: The buyer reference (BT-10), e.g. a cost centre or accounting reference
              requested by the buyer

          currency: Currency of the invoice (ISO 4217 currency code)

          customer_address: The address of the customer/buyer

          customer_address_recipient: The recipient name at the customer address. Also the customer contact name
              (BT-56) in the UBL.

          customer_company_id: Customer company ID. For Belgium this is the CBE number or their EUID (European
              Unique Identifier) number. In the Netherlands this is the KVK number.

          customer_email: The email address of the customer

          customer_id: The unique identifier for the customer in your system

          customer_name: The company name of the customer/buyer

          customer_peppol_id: Customer Peppol ID

          customer_phone: The telephone number of the customer contact (BT-57)

          customer_tax_id: Customer tax ID. For Belgium this is the VAT number. Must include the country
              prefix

          direction: The direction of the document: INBOUND (purchases) or OUTBOUND (sales)

          document_type: The type of document: INVOICE, CREDIT_NOTE, or DEBIT_NOTE

          due_date: The date when payment is due

          invoice_date: The date when the invoice was issued

          invoice_id: The unique invoice identifier/number

          invoice_total: The total amount of the invoice including tax (invoice_total = subtotal +
              total_tax + total_discount). Must be positive and rounded to maximum 2 decimals

          items: At least one line item is required

          note: Additional notes or comments for the invoice

          payment_term: The payment terms (e.g., 'Net 30', 'Due on receipt', '2/10 Net 30')

          preceding_invoice_date: The preceding invoice issue date (BT-26)

          preceding_invoice_id: The preceding invoice reference (BT-25): the number of the invoice this document
              corrects, for example the invoice a credit note credits

          previous_unpaid_balance: The previous unpaid balance from prior invoices, if any. Must be positive and
              rounded to maximum 2 decimals

          purchase_order: The purchase order reference number (BT-13)

          remittance_address: The address where payment should be sent or remitted to

          remittance_address_recipient: The recipient name at the remittance address

          rounding_amount: The amount added to the invoice total to round the amount for payment (BT-114),
              for example to whole kronor (amount_due = invoice_total + rounding_amount when
              nothing is prepaid). Can be negative. Between -5.00 and 5.00, rounded to maximum
              2 decimals

          sales_order: The sales order reference (BT-14) assigned by the seller

          service_address: The address where services were performed or goods were delivered

          service_address_recipient: The recipient name at the service address

          service_end_date: The end date of the service period or delivery period

          service_start_date: The start date of the service period or delivery period

          shipping_address: The shipping/delivery address

          shipping_address_recipient: The name of the deliver-to party (BT-70)

          state: The current state of the document: DRAFT, TRANSIT, FAILED, SENT, or RECEIVED

          subtotal: The taxable base of the invoice. Should be the sum of all line items -
              allowances (for example commercial discounts) + charges with impact on VAT. Must
              be positive and rounded to maximum 2 decimals

          tax_code: Tax category code of the invoice (e.g., S for standard rate, Z for zero rate, E
              for exempt)

          tax_currency: The VAT accounting currency (BT-6, ISO 4217 currency code), when VAT is
              accounted in a currency other than the invoice currency. Must differ from
              currency and requires total_tax_in_tax_currency

          total_discount: The net financial discount/charge of the invoice (non-VAT charges minus non-VAT
              allowances). Can be positive (net charge), negative (net discount), or zero.
              Must be rounded to maximum 2 decimals

          total_tax: The total tax amount of the invoice. Must be positive and rounded to maximum 2
              decimals

          total_tax_in_tax_currency: The total VAT amount in the VAT accounting currency tax_currency (BT-111). Does
              not add to invoice_total. Requires tax_currency. Rounded to maximum 2 decimals

          vatex: VAT exemption reason code (BT-121), from the VATEX code list. An exemption
              reason (vatex or vatex_note) is required for tax_code E, AE, K, G and O, and not
              allowed for S, Z, L and M

          vatex_note: VAT exemption reason text (BT-120). An exemption reason (vatex or vatex_note) is
              required for tax_code E, AE, K, G and O, and not allowed for S, Z, L and M

          vendor_address: The address of the vendor/seller

          vendor_address_recipient: The recipient name at the vendor address. Also the vendor contact name (BT-41)
              in the UBL, required when vendor and customer are both in Germany (DE-R-005).

          vendor_company_id: Vendor company ID. For Belgium this is the CBE number or their EUID (European
              Unique Identifier) number. In the Netherlands this is the KVK number.

          vendor_email: The email address of the vendor

          vendor_name: The name of the vendor/seller/supplier

          vendor_phone: The telephone number of the vendor contact (BT-42). Required when vendor and
              customer are both in Germany (DE-R-006); it must then hold at least 3 digits
              (DE-R-027, a warning).

          vendor_tax_id: Vendor tax ID. For Belgium this is the VAT number. Must include the country
              prefix

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/documents/",
            body=await async_maybe_transform(
                {
                    "allowances": allowances,
                    "amount_due": amount_due,
                    "attachments": attachments,
                    "billing_address": billing_address,
                    "billing_address_recipient": billing_address_recipient,
                    "buyer_reference": buyer_reference,
                    "charges": charges,
                    "currency": currency,
                    "customer_address": customer_address,
                    "customer_address_recipient": customer_address_recipient,
                    "customer_company_id": customer_company_id,
                    "customer_email": customer_email,
                    "customer_id": customer_id,
                    "customer_name": customer_name,
                    "customer_peppol_id": customer_peppol_id,
                    "customer_phone": customer_phone,
                    "customer_tax_id": customer_tax_id,
                    "direction": direction,
                    "document_type": document_type,
                    "due_date": due_date,
                    "invoice_date": invoice_date,
                    "invoice_id": invoice_id,
                    "invoice_total": invoice_total,
                    "items": items,
                    "note": note,
                    "payment_details": payment_details,
                    "payment_term": payment_term,
                    "preceding_invoice_date": preceding_invoice_date,
                    "preceding_invoice_id": preceding_invoice_id,
                    "previous_unpaid_balance": previous_unpaid_balance,
                    "purchase_order": purchase_order,
                    "remittance_address": remittance_address,
                    "remittance_address_recipient": remittance_address_recipient,
                    "rounding_amount": rounding_amount,
                    "sales_order": sales_order,
                    "service_address": service_address,
                    "service_address_recipient": service_address_recipient,
                    "service_end_date": service_end_date,
                    "service_start_date": service_start_date,
                    "shipping_address": shipping_address,
                    "shipping_address_recipient": shipping_address_recipient,
                    "state": state,
                    "subtotal": subtotal,
                    "tax_code": tax_code,
                    "tax_currency": tax_currency,
                    "tax_details": tax_details,
                    "total_discount": total_discount,
                    "total_tax": total_tax,
                    "total_tax_in_tax_currency": total_tax_in_tax_currency,
                    "vatex": vatex,
                    "vatex_note": vatex_note,
                    "vendor_address": vendor_address,
                    "vendor_address_recipient": vendor_address_recipient,
                    "vendor_company_id": vendor_company_id,
                    "vendor_email": vendor_email,
                    "vendor_name": vendor_name,
                    "vendor_phone": vendor_phone,
                    "vendor_tax_id": vendor_tax_id,
                },
                document_create_params.DocumentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"construct_pdf": construct_pdf}, document_create_params.DocumentCreateParams
                ),
            ),
            cast_to=DocumentResponse,
        )

    async def retrieve(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentResponse:
        """
        Get an invoice or credit note by ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return await self._get(
            path_template("/api/documents/{document_id}", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentResponse,
        )

    async def delete(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentDeleteResponse:
        """
        Delete an invoice or credit note

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return await self._delete(
            path_template("/api/documents/{document_id}", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentDeleteResponse,
        )

    async def create_from_pdf(
        self,
        *,
        file: FileTypes,
        customer_tax_id: Optional[str] | Omit = omit,
        vendor_tax_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentCreateFromPdfResponse:
        """Create a new invoice or credit note from a PDF file.

        If the 'ubl_document' field
        is set in the response, it indicates that sufficient details were extracted from
        the PDF to automatically generate a valid UBL document ready for sending. If
        'ubl_document' is not set, human intervention may be required to ensure
        compliance.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths({"file": file}, [["file"]])
        files = extract_files(cast(Mapping[str, object], body), paths=[["file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return await self._post(
            "/api/documents/pdf",
            body=await async_maybe_transform(body, document_create_from_pdf_params.DocumentCreateFromPdfParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "customer_tax_id": customer_tax_id,
                        "vendor_tax_id": vendor_tax_id,
                    },
                    document_create_from_pdf_params.DocumentCreateFromPdfParams,
                ),
            ),
            cast_to=DocumentCreateFromPdfResponse,
        )

    async def retrieve_lifecycle(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentLifecycle:
        """
        Get the lifecycle events stated about an invoice or credit note after creation
        (Peppol Message Level and Invoice Responses, partner status events), oldest
        first. Each event carries a route-agnostic canonical status next to the
        untouched native code of its source; native codes without a canonical
        equivalent have canonical_status null.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return await self._get(
            path_template("/api/documents/{document_id}/lifecycle", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentLifecycle,
        )

    async def retrieve_timeline(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentTimeline:
        """
        Get the timeline of events for an invoice or credit note, including creation,
        validation, transmission, and delivery events

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return await self._get(
            path_template("/api/documents/{document_id}/timeline", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentTimeline,
        )

    async def send(
        self,
        document_id: str,
        *,
        email: Optional[str] | Omit = omit,
        receiver_peppol_id: Optional[str] | Omit = omit,
        receiver_peppol_scheme: Optional[str] | Omit = omit,
        sender_peppol_id: Optional[str] | Omit = omit,
        sender_peppol_scheme: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentResponse:
        """Send an invoice or credit note via Peppol.

        By default, the sender and receiver
        Peppol IDs are derived from the company (tax) IDs in the document, regardless of
        whether the document was created from a UBL with a different endpoint ID. To
        explicitly set the sender or receiver Peppol ID, provide them via the query
        parameters (sender_peppol_scheme, sender_peppol_id, receiver_peppol_scheme,
        receiver_peppol_id).

        Args:
          email: Deprecated.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return await self._post(
            path_template("/api/documents/{document_id}/send", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "email": email,
                        "receiver_peppol_id": receiver_peppol_id,
                        "receiver_peppol_scheme": receiver_peppol_scheme,
                        "sender_peppol_id": sender_peppol_id,
                        "sender_peppol_scheme": sender_peppol_scheme,
                    },
                    document_send_params.DocumentSendParams,
                ),
            ),
            cast_to=DocumentResponse,
        )

    async def validate(
        self,
        document_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UblDocumentValidation:
        """
        Validate a UBL document according to Peppol BIS Billing 3.0

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not document_id:
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return await self._post(
            path_template("/api/documents/{document_id}/validate", document_id=document_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UblDocumentValidation,
        )


class DocumentsResourceWithRawResponse:
    def __init__(self, documents: DocumentsResource) -> None:
        self._documents = documents

        self.create = to_raw_response_wrapper(
            documents.create,
        )
        self.retrieve = to_raw_response_wrapper(
            documents.retrieve,
        )
        self.delete = to_raw_response_wrapper(
            documents.delete,
        )
        self.create_from_pdf = to_raw_response_wrapper(
            documents.create_from_pdf,
        )
        self.retrieve_lifecycle = to_raw_response_wrapper(
            documents.retrieve_lifecycle,
        )
        self.retrieve_timeline = to_raw_response_wrapper(
            documents.retrieve_timeline,
        )
        self.send = to_raw_response_wrapper(
            documents.send,
        )
        self.validate = to_raw_response_wrapper(
            documents.validate,
        )

    @cached_property
    def attachments(self) -> AttachmentsResourceWithRawResponse:
        return AttachmentsResourceWithRawResponse(self._documents.attachments)

    @cached_property
    def ubl(self) -> UblResourceWithRawResponse:
        return UblResourceWithRawResponse(self._documents.ubl)


class AsyncDocumentsResourceWithRawResponse:
    def __init__(self, documents: AsyncDocumentsResource) -> None:
        self._documents = documents

        self.create = async_to_raw_response_wrapper(
            documents.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            documents.retrieve,
        )
        self.delete = async_to_raw_response_wrapper(
            documents.delete,
        )
        self.create_from_pdf = async_to_raw_response_wrapper(
            documents.create_from_pdf,
        )
        self.retrieve_lifecycle = async_to_raw_response_wrapper(
            documents.retrieve_lifecycle,
        )
        self.retrieve_timeline = async_to_raw_response_wrapper(
            documents.retrieve_timeline,
        )
        self.send = async_to_raw_response_wrapper(
            documents.send,
        )
        self.validate = async_to_raw_response_wrapper(
            documents.validate,
        )

    @cached_property
    def attachments(self) -> AsyncAttachmentsResourceWithRawResponse:
        return AsyncAttachmentsResourceWithRawResponse(self._documents.attachments)

    @cached_property
    def ubl(self) -> AsyncUblResourceWithRawResponse:
        return AsyncUblResourceWithRawResponse(self._documents.ubl)


class DocumentsResourceWithStreamingResponse:
    def __init__(self, documents: DocumentsResource) -> None:
        self._documents = documents

        self.create = to_streamed_response_wrapper(
            documents.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            documents.retrieve,
        )
        self.delete = to_streamed_response_wrapper(
            documents.delete,
        )
        self.create_from_pdf = to_streamed_response_wrapper(
            documents.create_from_pdf,
        )
        self.retrieve_lifecycle = to_streamed_response_wrapper(
            documents.retrieve_lifecycle,
        )
        self.retrieve_timeline = to_streamed_response_wrapper(
            documents.retrieve_timeline,
        )
        self.send = to_streamed_response_wrapper(
            documents.send,
        )
        self.validate = to_streamed_response_wrapper(
            documents.validate,
        )

    @cached_property
    def attachments(self) -> AttachmentsResourceWithStreamingResponse:
        return AttachmentsResourceWithStreamingResponse(self._documents.attachments)

    @cached_property
    def ubl(self) -> UblResourceWithStreamingResponse:
        return UblResourceWithStreamingResponse(self._documents.ubl)


class AsyncDocumentsResourceWithStreamingResponse:
    def __init__(self, documents: AsyncDocumentsResource) -> None:
        self._documents = documents

        self.create = async_to_streamed_response_wrapper(
            documents.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            documents.retrieve,
        )
        self.delete = async_to_streamed_response_wrapper(
            documents.delete,
        )
        self.create_from_pdf = async_to_streamed_response_wrapper(
            documents.create_from_pdf,
        )
        self.retrieve_lifecycle = async_to_streamed_response_wrapper(
            documents.retrieve_lifecycle,
        )
        self.retrieve_timeline = async_to_streamed_response_wrapper(
            documents.retrieve_timeline,
        )
        self.send = async_to_streamed_response_wrapper(
            documents.send,
        )
        self.validate = async_to_streamed_response_wrapper(
            documents.validate,
        )

    @cached_property
    def attachments(self) -> AsyncAttachmentsResourceWithStreamingResponse:
        return AsyncAttachmentsResourceWithStreamingResponse(self._documents.attachments)

    @cached_property
    def ubl(self) -> AsyncUblResourceWithStreamingResponse:
        return AsyncUblResourceWithStreamingResponse(self._documents.ubl)
