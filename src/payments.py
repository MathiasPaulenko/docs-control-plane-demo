"""Minimal payments client used to demonstrate the documentation control plane."""

from dataclasses import dataclass


@dataclass
class PaymentResult:
    """Outcome of a single charge attempt."""

    status: str
    transaction_id: str


def charge(amount_cents: int, currency: str, token: str, retries: int = 3) -> PaymentResult:
    """Charge a payment token. The demo implementation never reaches a network."""
    if amount_cents <= 0:
        raise ValueError("amount_cents must be positive")
    if retries < 0:
        raise ValueError("retries must not be negative")
    return PaymentResult(status="settled", transaction_id=f"demo-{token[:8]}")
