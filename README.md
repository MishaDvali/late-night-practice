# late-night-practice`

## Visualisation

`src/visualisation` is a window any project here can draw on. To see the demo:

```
pip install -r requirements.txt
cd src
python -m visualisation.demo
```

Every project keeps its own logic and loop, and only tells the window what to draw:

```python
from visualisation import Window

window = Window(title="Boids")
while window.is_open():
    # move your things here
    window.draw_triangle(x=100, y=200, angle=0)
    window.show()
```
