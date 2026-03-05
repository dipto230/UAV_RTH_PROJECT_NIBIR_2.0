import time
import pyvista as pv

plotter = pv.Plotter()

# Ground
plane = pv.Plane(i_size=200, j_size=200)
plotter.add_mesh(plane, color="lightgreen")

# UAV mesh
sphere = pv.Sphere(radius=2)
uav_mesh = plotter.add_mesh(sphere, color="red")

# store previous position
prev_x = 0
prev_y = 0

plotter.show(auto_close=False)

while True:

    try:
        with open("../simulation/uav_data.txt","r") as f:
            data = f.read().split()

        x = float(data[0])
        y = float(data[1])

        dx = x - prev_x
        dy = y - prev_y

        sphere.translate((dx, dy, 0), inplace=True)

        prev_x = x
        prev_y = y

        plotter.render()
        plotter.update()

    except:
        pass

    time.sleep(0.1)
