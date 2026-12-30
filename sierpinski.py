#sierpinski triangle using an iterated function system

import math
import matplotlib.pyplot as plt

#settings
ITERATIONS = 7 #keep it 10 or less
COLOUR = "darkblue"

#three contraction maps
def T1(x,y):
    return (x/2,y/2)

def T2(x,y):
    return (x/2 + 1/2,y/2)

def T3(x,y):
    return (x/2 + 1/4,y/2 + math.sqrt(3)/4)

def apply_maps(triangles):
    """Every triangle becomes three smaller triangles"""
    new_triangles=[]
    for T in [T1,T2,T3]:
        for triangle in triangles:
            new_triangles.append([T(x,y) for x,y in triangle])
    return new_triangles

def build(iterations):
    #starting with one big triangle
    triangles = [[(0,0),(1,0),(1/2,math.sqrt(3)/2)]]
    for i in range(iterations):
        triangles=apply_maps(triangles)
    return triangles

def main():
    triangles = build(ITERATIONS)

    for triangle in triangles:
        xs = [x for x,y in triangle]
        ys = [y for x,y in triangle]
        plt.fill(xs,ys,colour = COLOUR,linewidth=0)

    plt.title(f"Sierpinski triangle ({ITERATIONS} iterations)")
    plt.axis("equal")
    plt.axis("off")
    plt.savefig("sierpinski.png",dpi=200,bbox_inches="tight")
    plt.show()


main()