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
        energy = float(data[2])

        x_list.append(x)
        y_list.append(y)

        plt.clf()

        plt.plot(x_list, y_list, color='blue', linewidth=2, label="Flight Path")

        plt.scatter(x, y, color='red', s=120, label="UAV")

        plt.scatter(HOME_X, HOME_Y, color='green', s=120, label="Home")

        # Emergency condition
        if energy <= 73:
            plt.text(x, y+5, "EMERGENCY LANDING", color="red", fontsize=14)

        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.title("UAV Flight Monitoring")

        plt.grid(True)
        plt.legend()

        plt.pause(0.1)

    except Exception as e:
        print(e)

    time.sleep(0.5)
