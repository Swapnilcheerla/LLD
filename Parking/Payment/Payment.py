# many forms as we know Payment class it has pay we have inherherant method and override that method many time as we want 
# like credit card pay,cash pay
# this is called as polymorphism

class Payment:
    def pay(self, amount):
        raise NotImplementedError("Subclasses must implement pay()")
class CashPayment(Payment):
    def pay(self, amount):
         
        print("paymnet done using cash",amount)
        return True
     

class CreditCardPayment(Payment):
    def pay(self, amount):
         
        print("paymnet done using credit card",amount)
        return True
class WalletPayment(Payment):
    def pay(self, amount):
         
        print("paymnet done using wallet",amount)
        return True