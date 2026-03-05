import time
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
        voltage = float(data[2])

        x_list.append(x)
        y_list.append(y)

        plt.clf()

        # UAV path
        plt.plot(x_list, y_list, color='blue', linewidth=2, label="Flight Path")

        # UAV current position
        plt.scatter(x, y, color='red', s=100, label="UAV")

        # Home position
        plt.scatter(HOME_X, HOME_Y, color='green', s=120, label="Home")

        # Emergency Landing condition
        if voltage < 14.5:
            plt.text(x, y+2, "⚠ Emergency Landing", color='red', fontsize=12)

        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.title("UAV Flight Monitoring")

        plt.legend()
        plt.grid(True)

        plt.pause(0.1)

    except Exception as e:
        print(e)

    time.sleep(0.5)
