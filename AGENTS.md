# Rag paper: notes for AI agents

Handmade rag paper from about 1800 for Blender and Cycles, with the lines of the mould, brown spots and dirty folds, and ink that sinks in and browns. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Rag paper.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['New rag paper', 'Rag paper', 'Old rag paper', 'Smooth rag paper']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **New rag paper**, **Rag paper**, **Old rag paper**, **Smooth rag paper**.
- **UVs:** it reads a UV map called `UVMap`, where 1 unit is 1 metre.
- **Optional point attributes, 0 to 1:** `edge`, `crease`, `grime`, `damp`.
- **Node groups:** `Rag paper` is the sheet, and `Ink on paper` goes over it.

## Change it

The script is `paper-rag/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Look at it close up and from a few metres away.
