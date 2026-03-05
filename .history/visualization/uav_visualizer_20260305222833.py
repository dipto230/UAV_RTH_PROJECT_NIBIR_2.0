import time
import pyvista as pv

plotter = pv.Plotter()

plane = pv.Plane(i_size=200, j_size=200)
plotter.add_mesh(plane, color="lightgreen")

sphere = pv.Sphere(radius=2)
plotter.add_mesh(sphere, color="red")

plotter.show(auto_close=False)

while True:

    try:
        with open("../simulation/uav_data.txt","r") as f:
            data = f.read().split()

        x = float(data[0])
        y = float(data[1])

        sphere.points += [x - sphere.center[0], y - sphere.center[1], 0]

        plotter.render()
        plotter.update()

    except Exception as e:
        print(e)

    time.sleep(0.1)
