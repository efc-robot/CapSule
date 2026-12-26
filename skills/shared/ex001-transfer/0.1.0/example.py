"""Print the offline plan. Finger values are simulation references."""
from skill import call

if __name__ == "__main__":
    print(call("plush", (-0.015, -0.005, 0.009), -0.060))
