from ParkingSpot import SIZE_RANK
class ParkingLevel:
    def __init__(self,level_number):
        self.level_number=level_number
        self.spots=[]
    def add_spot(self,spot):
        self.spots.append(spot)
        self.spots.sort(key=lambda spot: SIZE_RANK[spot.size])
    def find_available_spot(self, vehicle):
        for spot in self.spots:
            if spot.can_fit(vehicle):
                return spot

        return None