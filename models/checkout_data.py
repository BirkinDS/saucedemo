from dataclasses import dataclass

@dataclass(frozen=True)
class CheckoutData:
    first_name: str
    last_name: str
    postal_code: str

STANDARD_CHECKOUT = CheckoutData("Dmitry", "Birkin", "127566")
