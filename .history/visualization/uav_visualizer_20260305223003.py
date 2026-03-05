import time
import matplotlib.pyplot as plt

plt.ion()  # interactive mode

x_list = []
y_list = []

while True:

    try:
        with open("../simulation/uav_data.txt","r") as f:
            data = f.read().split()

        x = float(data[0])
        y = float(data[1])

        x_list.append(x)
        y_list.append(y)

        plt.clf()
        plt.plot(x_list, y_list, marker='o')

        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.title("UAV Flight Path")

        plt.pause(0.1)

    except Exception as e:
        print(e)

    time.sleep(0.5)
