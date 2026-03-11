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
        with open("../simulation/uav_data.txt","r") as f:
            data = f.read().split()

        x = float(data[0])
        y = float(data[1])
        voltage = float(data[2])
        temperature = float(data[3])

        cell_voltage = voltage / 4

        x_list.append(x)
        y_list.append(y)

        plt.clf()

        for i in range(len(x_list)-1):
            alpha_val = (i+1)/len(x_list)
            plt.plot(x_list[i:i+2], y_list[i:i+2], color='blue', alpha=alpha_val)

        plt.scatter(x, y, color='red', s=150, label="UAV")
        plt.scatter(HOME_X, HOME_Y, color='green', s=150, label="Home")

        distance = math.sqrt((x - HOME_X)**2 + (y - HOME_Y)**2)

        status = "NORMAL FLIGHT"
        color = "green"

        if 3.3 >= cell_voltage > 3.0:
            status = "RETURN TO HOME"
            color = "orange"

        if cell_voltage <= 3.0:
            status = "EMERGENCY LANDING"
            color = "red"

        if 44 <= temperature <= 51:
            status = "TEMP RETURN HOME"
            color = "orange"

        if temperature > 51:
            status = "TEMP EMERGENCY"
            color = "red"

        plt.text(-20,120,f"Cell Voltage: {cell_voltage:.2f}V",fontsize=11,color=color)
        plt.text(-20,110,f"Temperature: {temperature:.1f}C",fontsize=11)
        plt.text(-20,100,f"Mode: {status}",fontsize=11)

        plt.text(-20,90,f"Distance: {distance:.2f} m",fontsize=11)

        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.title("UAV Autonomous Telemetry Dashboard")

        plt.grid(True)
        plt.legend()

        plt.xlim(-50,150)
        plt.ylim(-50,150)

        plt.pause(0.1)

    except Exception as e:
        print(e)

    time.sleep(0.5)