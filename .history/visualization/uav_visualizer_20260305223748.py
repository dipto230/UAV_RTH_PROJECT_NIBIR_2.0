import time
import math
import matplotlib.pyplot as plt

plt.ion()

x_list = []
y_list = []

HOME_X = 0
HOME_Y = 0

while True:

    try:
        with open("simulation/uav_data.txt","r") as f:
            data = f.read().split()

        x = float(data[0])
        y = float(data[1])
        energy = float(data[2])

        x_list.append(x)
        y_list.append(y)

        plt.clf()

        # Flight path with fade effect
        for i in range(len(x_list)-1):
            alpha_val = (i+1)/len(x_list)
            plt.plot(x_list[i:i+2], y_list[i:i+2], color='blue', alpha=alpha_val)

        # UAV position
        plt.scatter(x, y, color='red', s=150, label="UAV")

        # Home position
        plt.scatter(HOME_X, HOME_Y, color='green', s=150, label="Home")

        # Direction Arrow
        if len(x_list) > 1:
            dx = x_list[-1] - x_list[-2]
            dy = y_list[-1] - y_list[-2]

            plt.quiver(
                x_list[-2], y_list[-2],
                dx, dy,
                angles='xy', scale_units='xy',
                scale=1, color='red'
            )

        # Distance from home
        distance = math.sqrt((x - HOME_X)**2 + (y - HOME_Y)**2)

        # Battery color
        battery_color = "green"
        if energy < 50:
            battery_color = "orange"
        if energy < 30:
            battery_color = "red"

        # Telemetry text
        plt.text(-20,120,f"Battery: {energy:.1f}%",fontsize=11,color=battery_color)
        plt.text(-20,110,f"Distance From Home: {distance:.2f} m",fontsize=11)

        # Emergency condition
        if energy <= 73:
            plt.text(x, y+6, "EMERGENCY LANDING", color="red", fontsize=14)

            # return-to-home line
            plt.plot([x, HOME_X],[y, HOME_Y],'r--',label="Return Path")

        # Graph styling
        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.title("Autonomous UAV Telemetry Dashboard")

        plt.grid(True)
        plt.legend()

        # Fixed map scale
        plt.xlim(-50,150)
        plt.ylim(-50,150)

        plt.pause(0.1)

    except Exception as e:
        print(e)

    time.sleep(0.5)
