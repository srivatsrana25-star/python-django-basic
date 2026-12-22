# 3. Simulate a traffic light: Red = Stop, Yellow = Wait, Green = Go.

color = input("Enter traffic light color (Red/Yellow/Green): ").strip().lower()

if color == "red":
    print("Stop")
elif color == "yellow":
    print("Wait")
elif color == "green":
    print("Go")
else:
    print("Invalid traffic light color.")
