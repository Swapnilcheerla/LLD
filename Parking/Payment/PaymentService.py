
class PaymentService:
    def __init__(self, pricing_strategy):
        self.pricing_strategy = pricing_strategy

    def process_payment(self, ticket, payment_method):
        hours = ticket.calculate_duration()

        amount = self.pricing_strategy.calculate_fee(
            ticket.vehicle.vehicle_type,
            hours
        )

        return payment_method.pay(amount)