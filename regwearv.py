import numpy as np
import functools, itertools
import matplotlib.pyplot as plt
from matplotlib.collections import PatchCollection
from matplotlib.patches import Polygon
#%matplotlibinline

fig, ax = plt.subplots(1)

N = 1
nfloors = np.random.rand(N)  # some random data
cmap = plt.get_cmap('RdYlBu')
colors = cmap(nfloors)  # convert nfloors to colors that we can use later


def draw_shape(cortej1, cortej2):
    patch = []
    # передаём кортеж с кортежами, один кортеж - координата точки
    polygon1 = Polygon(cortej1, closed=True)
    patch.append(polygon1)
    polygon2 = Polygon(cortej2, closed=True)
    patch.append(polygon2)

    collection = PatchCollection(patch)

    ax.add_collection(collection)

    collection.set_color(colors)

    ax.autoscale_view()
    plt.show()


def gen_triangle(count=100, height=1, width=1, distance=1):
    patch = []
    for i in range(count):
        cortej = ((0 + i * distance + i * width, 0), (width / 2, height), (0 + i * distance + i * width + width, 0))
        polygon = Polygon(cortej, closed=True)
        patch.append(polygon)

    collection = PatchCollection(patch)

    ax.add_collection(collection)

    collection.set_color(colors)

    ax.autoscale_view()
    plt.show()


draw_shape(((5, 5), (7, 7), (6, 5)), ((2, 2), (9, 9), (8, 7)))
# gen_triangle()

