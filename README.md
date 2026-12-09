# Kitbah walk-through

A first-person 3D walk-through of the whole 9th floor (TAHA Function Room, Building B) as set up for the Anawin & Nadia
Kitbah on 1 January 2027: the banquet room with stage and tables, foyer, buffet gallery, terrace, toilets and corridors.

**Open it:** https://atifvongson.github.io/kitbah-walkthrough/

## Controls

- Computer: W A S D or the arrow keys walk, Shift walks faster, the mouse looks around, Esc releases the mouse.
- Phone or tablet: drag on the left half to walk, drag on the right half to look.
- The list on the right jumps to a viewpoint; clicking the floor plan bottom left moves you there.
- "มุมสูง" orbits the whole floor from above; "ซ่อนเพดาน" hides the ceilings.

The first load downloads an 11.7 MB model.

## Run it on a Windows PC without the internet site

Double-click `Open Walk-through.bat` (needs Python). It serves this folder on http://127.0.0.1:8731/ and opens it.
Opening `index.html` directly does not work, because the page fetches the model.

## Files

- `index.html`: the page (three.js 0.169 from jsDelivr).
- `floor.glb`: the model, exported from the Blender build with Draco compression; doors shown open.
- `scene.json`: viewpoints (the render cameras) and lamp positions.
- `minimap.jpg`: the floor plan, from render 7 "Plan with foyer".
- `tools/export_glb.py`: `blender -b "Anawin Kitbah Room.blend" -P tools/export_glb.py -- <out folder>` writes
  floor.glb and scene.json. `tools/make_minimap.py <render 7 png> minimap.jpg` makes the minimap.

Room positions, finishes and the ceiling height are estimates from photos and floor plans, not survey measurements.
