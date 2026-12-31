# Rag paper

Handmade rag paper from about 1800 for Blender and Cycles, with the lines of the mould, brown spots and dirty folds, and ink that sinks in and browns.

This repository has materials only, with no models.

![A new sheet, a folded letter and a rolled map](images/preview.jpg)

## Files

| File | Textures |
|---|---|
| `Rag paper.blend` | None. It works at any distance |

## How to use it

1. Link or append the material you want:

| Material | For |
|---|---|
| **New rag paper** | Fresh sheets |
| **Rag paper** | Letters and maps a few years old |
| **Old rag paper** | Yellowed, spotted sheets |
| **Smooth rag paper** | Better paper, without mould lines |

2. Give your model a UV map called `UVMap`, scaled so that 1 UV unit is 1 metre.

**To write or draw on it,** append the node group **Ink on paper** and put it between **Rag paper** and the Principled BSDF. Give **Ink** a picture that is white where the ink is. It has settings for **Ink colour**, **Browning** and **Bleed**. [Survey map](https://github.com/StoryUniverseStudio/survey-map) is an example.

The mould lines are at their real size: 8 fine wires to a centimetre, and thicker ones about 25 mm apart.

![Ink on the paper, close up](images/ink.jpg)

### Optional: wear and dirt

If your model has these point attributes, from 0 to 1, the material responds to them. Without them, it looks clean.

| Attribute | Shows |
|---|---|
| `edge` | The thin, darker edge of the sheet |
| `crease` | Folds, where dirt collects |
| `grime` | Dirt from hands |
| `damp` | Water stains |

**To change its colour or age,** append it and change **Paper colour** and **Age** on the **Rag paper** node.

Made and tested in Blender 5.3 with Cycles. Older versions haven't been tested.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included, and the paper uses no images. The wooden boards in the pictures are [Wooden board](https://github.com/StoryUniverseStudio/wooden-board) with [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged), which use the textures below.

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** the script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The materials are the same
- **1.0.0:** first version
