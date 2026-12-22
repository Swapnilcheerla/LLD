from datetime import datetime
from Payment import Payment,PricingStrategy 
class ParkingTicket:
    def __init__(self, reservation_id, vehicle, spot):
        self.reservation_id = reservation_id
        self.vehicle = vehicle
        self.spot=spot
        self.entry_time = datetime.now()
        self.exit_time = None
    def calculate_duration(self):
        end_time = self.exit_time or datetime.now()
        duration = end_time - self.entry_time

        return duration.total_seconds() / 3600
    
    def calculate_payment(self, pricing_strategy):  
        ticket_duration=self.calculate_duration()
    
        return pricing_strategy.calculate_fee( self.vehicle.vehicle_type,ticket_duration)
        