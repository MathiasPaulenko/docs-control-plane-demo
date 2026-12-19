"""Minimal payments client used to demonstrate the documentation control plane."""

from dataclasses import dataclass


@dataclass
class PaymentResult:
    """Outcome of a single charge attempt."""

    status: str
    transaction_id: str


def charge(amount_cents: int, currency: str, token: str, timeout_seconds: float = 10.0) -> PaymentResult:
    """Charge a payment token. The demo implementation never reaches a network."""
    if amount_cents <= 0:
        raise ValueError("amount_cents must be positive")
<<<<<<< HEAD
    if timeout_seconds <= 0:
        raise ValueError("timeout_seconds must be positive")
    return PaymentResult(status="settled", transaction_id=f"demo-{token[:8]}")
=======
    transaction_id = f"demo-{token[:8]}"
    return PaymentResult(status="settled", transaction_id=transaction_id)
>>>>>>> origin/main
