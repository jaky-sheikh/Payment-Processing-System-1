class Payment:
    def process_payment(self):
        print("Processing ...")
class CreditCard(Payment):
    def process_payment(self):
        print("Processing payment through Credit Card")
class PayPal(Payment):
    def process_payment(self):
        print("Processing payment through PayPal")
class BankTransfer(Payment):
    def process_payment(self):
        print("Processing payment through Bank Transfer")
payments = [CreditCard(), PayPal(), BankTransfer()]
for payment in payments:
    payment.process_payment()