import time
import math
import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-darkgrid")
plt.ion()

x_list = []
y_list = []

HOME_X = 0
HOME_Y = 0

while True:

    try:

        # read telemetry data
        with open("simulation/uav_data.txt", "r") as f:
            data = f.read().split()

        x = float(data[0])
        y = float(data[1])
        energy = float(data[2])

        # battery percent
        battery_percent = (energy / 100) * 100

        # distance calculation
        distance = math.sqrt((x - HOME_X)**2 + (y - HOME_Y)**2)

        x_list.append(x)
        y_list.append(y)

        plt.clf()

        # flight path
        plt.plot(x_list, y_list, color='blue', linewidth=2, label="Flight Path")

        # UAV position
        plt.scatter(x, y, color='red', s=200, marker="^", label="UAV")

        # home position
        plt.scatter(HOME_X, HOME_Y, color='green', s=150, label="Home")

        # telemetry text
        plt.text(-45, 130, f"Battery: {battery_percent:.1f}%", fontsize=12, color="red")
        plt.text(-45, 120, f"Distance From Home: {distance:.2f} m", fontsize=12)

        # emergency condition
        if energy <= 73:

            # return path
            plt.plot([x, HOME_X], [y, HOME_Y],
                     color='red',
                     linestyle='dashed',
                     linewidth=2,
                     label="Return Path")

            plt.text(x-15, y+10,
                     "EMERGENCY LANDING",
                     color="red",
                     fontsize=14,
                     fontweight="bold")

        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.title("Autonomous UAV Telemetry Dashboard")

        plt.xlim(-50, 150)
        plt.ylim(-50, 150)

        plt.grid(True)
        plt.legend()

        plt.pause(0.1)

    except Exception as e:
        print(e)

    time.sleep(0.5)
