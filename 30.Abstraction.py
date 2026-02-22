#Define an abstract class Payment with a method process_payment(amount). 
#Create subclasses CreditCardPayment and PayPalPayment. 

from abc import ABC,abstractmethod

class Payment(ABC):
    @abstractmethod
    def process_payment(self,amount):
        pass
class CreditCardPayment(Payment):
    def process_payment(self, amount):
        print(f"process of credit card payment $ {amount} via securegate")

class PayPalPayment(Payment):
    def process_payment(self, amount):
        print(f"process of  PayPalpayment $ {amount} via PayPal")

credit=CreditCardPayment()
paypal=PayPalPayment()


for p in [credit,paypal]:
    p.process_payment(100)

