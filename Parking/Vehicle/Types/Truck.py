import Vehicle

class Truck(Vehicle):
    def __init__(self,licence_plate):
        super().__init__(licence_plate,"large","truck")
