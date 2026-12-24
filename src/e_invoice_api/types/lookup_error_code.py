from typing_extensions import Literal, TypeAlias

__all__ = ["LookupErrorCode"]

LookupErrorCode: TypeAlias = Literal[
    "dns_not_found",
    "dns_error",
    "timeout",
    "connect_error",
    "tls_error",
    "blocked_destination",
    "http_error",
    "parse_error",
    "smp_error",
    "certificate_error",
    "internal_error",
]
