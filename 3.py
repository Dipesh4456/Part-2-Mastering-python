class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours


# Main program
BMW = Car("ABC-123", 142)

# Set current speed
BMW.current_speed = 60

# Drive for 1.5 hours
BMW.drive(1.5)

# Print all properties
print("Registration number:", BMW.registration_number)
print("Maximum speed:", BMW.max_speed, "km/h")
print("Current speed:", BMW.current_speed, "km/h")
print("Travelled distance:", BMW.travelled_distance, "km")