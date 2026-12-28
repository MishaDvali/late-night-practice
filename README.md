# late-night-practice

Small Python projects we make for fun. The finished ones run in the browser at
https://mishadvali.github.io/late-night-practice/

## Folders

```
src/
  boids/           a project
  wanderers/       a project, small enough to copy from
  visualisation/   the window that any project can draw on
website/           the web pages that show the projects
```

## Run a project

```
pip install -r requirements.txt
cd src
python -m wanderers.main
```

## Start a project

Make a folder in `src` with a `main.py`. To draw, use the window:

```python
from visualisation import Window

window = Window(title="Boids")
while window.is_open():
    # move your things here
    window.draw_triangle(x=100, y=200, angle=0)
    window.show()
```

## Show it online

Add an `about.json` next to your `main.py`:

```json
{
  "title": "Wanderers",
  "author": "Misha",
  "description": "Fifty triangles swimming around at random."
}
```

Once that is on `main`, the website updates by itself. Your code needs no changes.
