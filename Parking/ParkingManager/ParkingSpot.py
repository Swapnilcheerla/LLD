from enum import Enum
from datetime import datetime,timedelta
import threading

SIZE_RANK = {
    "small": 1,
    "medium": 2,
    "large": 3
}
class SpotStatus(Enum):
    AVAILABLE = "available"
    RESERVED = "reserved"
    OCCUPIED = "occupied"

class ParkingSpot:
    def __init__(self,spot_id,size): 
        self.spot_id=spot_id
        self.status=SpotStatus.AVAILABLE
        self.reservation_id=None
        self.vehicle=None
        self.size = size
        self.reservation_expires_at=None
        self.lock = threading.Lock()

    def can_fit(self,vehicle):
        if self.status ==SpotStatus.available and  SIZE_RANK[self.size]>=SIZE_RANK[vehicle.required_size]:
            return True
        else:
            return False
    def reserve_spot(self,vehicle,reservation_id):
        with self.lock:
            if not self.can_fit(vehicle):
                return False
            self.status=SpotStatus.RESERVED
            self.reservation_id=reservation_id
            self.vehicle=vehicle
            self.reservation_expires_at=datetime.now()+timedelta(minutes=5)
            return True
    def expire_reservation(self):
        if  self.status==SpotStatus.RESERVED and self.reservation_expires_at is not None and datetime.now()>=self.reservation_expires_at:
            self.status=SpotStatus.AVAILABLE
            self.reservation_id=None
            self.vehicle=None
            self.reservation_expires_at=None
        
        else:
            False
    def confirm_reservation(self, reservation_id):
        # spot needed to be reserved and
        #  has to be within expiration 
        # spot reservation id to be current reservation id
        if (self.status==SpotStatus.RESERVED 
            and self.reservation_expires_at is not None 
            and datetime.now()<self.reservation_expires_at
            and  self.reservation_id == reservation_id) :
            self.status=SpotStatus.OCCUPIED
            self.reservation_expires_at=None
            return True


        return False
    def remove_vehicle(self):
        if self.status == SpotStatus.OCCUPIED:
            self.status=SpotStatus.AVAILABLE
            self.reservation_id=None
            self.vehicle=None
            self.reservation_expires_at=None
            return True
        else:
            return False