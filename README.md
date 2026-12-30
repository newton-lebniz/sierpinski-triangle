# Sierpinski Triangle (IFS)

A small Python program that draws the Sierpinski triangle.

## How it works

1. Start with one equilateral triangle.
2. Apply the three maps T1, T2 and T3. Each makes a half-size copy in one corner.
3. Repeat. After n iterations there are 3^n small triangles.

Each map is a contraction with ratio 1/2, so the iterations settle to one fixed shape (the attractor).

## How to run

```
pip install -r requirements.txt
python3 sierpinski.py
```

Or open `sierpinski.ipynb` with Jupyter. Change `ITERATIONS` and `COLOUR` to experiment.

## Comparison with the Mandelbrot set

| | Sierpinski triangle | Mandelbrot set |
|---|---|---|
| Rule | three linear (affine) contraction maps | one non-linear map, z = z^2 + c |
| What we iterate | a shape: all three maps are applied to it | a number z, separately for each point c |
| What changes per pixel | nothing, shapes are built directly | the constant c |
| Stopping | chosen number of iterations | escape (abs(z) > 2) or maximum iterations |
| Colour | one colour, a point is in or out | based on escape time |
| Self-similarity | exact: three half-size copies of itself | approximate: small copies appear, slightly distorted |
| Dimension | log 3 / log 2, about 1.585 | the set has area; its boundary has dimension 2 |

**In short:** the Sierpinski triangle is *built* by repeatedly shrinking and copying a shape, while the Mandelbrot set is *tested* point by point. Both show that a simple rule repeated many times can give a very detailed shape.
