import math
class PricingStrategy:
    def __init__(self, car_rate, motorcycle_rate, truck_rate):
        self.rates = {
            "car": car_rate,
            "motorcycle": motorcycle_rate,
            "truck": truck_rate
        }
    def calculate_fee(self, vehicle_type, hours):
        
        return self.rates[vehicle_type]* math.ceil(hours) 