class Car:
    def __init__(self, plate_numb, max_speed):
        self.plate_numb = plate_numb
        self.max_speed = max_speed
        self.current_speed = 0

    def accelerate(self, change ):
        self.current_speed += change

        if self.current_speed < 0:
            self.current_speed = 0
        if self.current_speed > self.max_speed:
                self.current_speed = self.max_speed
