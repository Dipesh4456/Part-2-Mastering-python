from main import Car
        # MAIN PROGRAM (no indentation here!)
BMW = Car("ABC-123", 150)

# Increase speed step by step
BMW.accelerate(30)
BMW.accelerate(70)
BMW.accelerate(50)

# Print current speed
print("Current speed:", BMW.current_speed)

# Emergency brake
BMW.accelerate(-200)

# Print final speed
print("Final speed after emergency brake:", BMW.current_speed)


