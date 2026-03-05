import time
import pyvista as pv

plotter = pv.Plotter()

# Ground
plane = pv.Plane(i_size=200, j_size=200)
plotter.add_mesh(plane, color="lightgreen")

# UAV model
sphere = pv.Sphere(radius=2)
uav = plotter.add_mesh(sphere, color="red")

plotter.show(auto_close=False)

while True:

    try:
        with open("../simulation/uav_data.txt","r") as f:
            data = f.read().split()

        x = float(data[0])
        y = float(data[1])

        uav.set_position((x, y, 10))

        plotter.render()
        plotter.update()

    except:
        pass

    time.sleep(0.1)