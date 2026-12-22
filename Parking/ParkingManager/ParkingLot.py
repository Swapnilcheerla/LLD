import ParkingLevel as ParkingLevel
from ParkingSpot import SIZE_RANK
class ParkingLot:
    def __init__(self):
        self.levels=[]
    def find_available_spot(self, vehicle):
        best_spot=None
        for level in self.levels:
            spot=level.find_available_spot(vehicle)  # this already find the spot that fits the vehicle size
            if spot is  None:
                continue
            if spot.size == vehicle.required_size:
                return spot
                
            if best_spot is None or SIZE_RANK[spot.size]<SIZE_RANK[best_spot.size]:
                
        
                best_spot=spot
            
        return best_spot
    def reserve_vehicle(self, vehicle, reservation_id):
        retries = 3

        while retries > 0:
            spot = self.find_available_spot(vehicle)

            if spot is None:
                return None

            if spot.reserve_spot(vehicle, reservation_id):
                return spot

            retries -= 1

        return None