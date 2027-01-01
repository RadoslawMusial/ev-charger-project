import re

from src.charger import Charger
from src.session import ChargingSession

list_of_available_company_cards = ["VISA", "MasterCard"]



def is_valid_card(card_id:str, card_company:str) -> bool:
    card_id_count_symbols = card_id.replace(" ", "")
    return bool(re.fullmatch(r"[0-9]{16}", card_id_count_symbols) and card_company in list_of_available_company_cards)


class PaymentDeclinedError(Exception):
    """Bank odrzucił płatnosć"""


class FakeBank:

    def __init__(self, accept:bool = True):
        self.accept = accept

    def accept(self,card:str, amount:float)->bool:
        return self.accept

class Payment():
    def __init__(self,card_ID,card_company, payment:bool, bank_acceptation:bool, bank, amount:float):
        if is_valid_card(card_ID, card_company):
            raise ValueError("Karta jest niepoprawna")
        self.payment = payment
        self.bank = bank
        self.card_id = card_ID
        self.card_company = card_company
        self.bank_acceptation = bank
        self.amount = amount

    def authorize(self):
        if not is_valid_card(self.card_id , self.card_company):
            raise ValueError ("This card type is not accepted")

        answer = self.bank.accept(self.card_id, self.amount)

        if not answer:
            raise ValueError("Bank rejected transaction")
        return answer



















