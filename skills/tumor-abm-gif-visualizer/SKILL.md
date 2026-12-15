---
name: tumor-abm-gif-visualizer
description: Generate animated GIF visualizations from tumor ABM simulation outputs, supporting 2D slice views, 3D rotating views, timelapse, composite, and slice animation modes with clone/phenotype/lesion coloring.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---

# Tumor ABM GIF Visualizer

Use this skill when the user wants to generate animated GIFs from tumor ABM simulation outputs to visualize growth dynamics, clonal evolution, and spatial structure over time.

> **Note on the reference implementation.** The `make_gif.py` CLI below is a stand-in for your own GIF-generation entry point. The modes, color options, and design guidance are the reusable part; adapt the script name, import path, and option names to match your implementation.

## Quick Start

```bash
# 2D slice view (XY plane, clone-colored)
python make_gif.py <run_dir>

# 3D rotating view of the final step
python make_gif.py <run_dir> --mode 3d_rotation --color-by clone_id --fps 15

# 3D timelapse with slow rotation as tumor grows
python make_gif.py <run_dir> --mode 3d_timelapse --color-by phenotype --fps 10

# Composite view (2D + 3D side by side)
python make_gif.py <run_dir> --mode composite --fps 10 --width 1200

# Slice animation through Z-axis
python make_gif.py <run_dir> --mode slice_animation --slice-axis z
```

## Modes

| Mode | Description |
|------|-------------|
| `2d` | 2D slice view (xy/xz/yz) animated over time. Shows growth dynamics in a single plane. |
| `3d_rotation` | 360-degree rotating 3D view of the final step. Best for inspecting the final tumor structure. |
| `3d_timelapse` | 3D view with slow rotation as the tumor grows over time. Best for understanding growth dynamics in 3D. |
| `composite` | Side-by-side 2D slice + 3D view. Shows both perspectives simultaneously. |
| `slice_animation` | Animate through tumor cross-sections (x/y/z axis) at a given step. Best for internal structure. |

## Color Options

| Option | Description |
|--------|-------------|
| `clone_id` | Each clone gets a unique color. Best for visualizing clonal expansion. |
| `phenotype` | Red = advantaged, cyan = neutral. Best for visualizing selection. |
| `lesion_id` | Each lesion (primary + metastases) gets a unique color. Best for metastasis. |
| `driver_count` | Red intensity scales with driver mutation count. Best for mutation burden. |

## CLI Arguments

```
python make_gif.py <run_dir> [options]

Options:
  -o, --output PATH       Output GIF path (default: <run_dir>/growth_animation_<mode>.gif)
  --mode MODE             GIF mode: 2d, 3d_rotation, 3d_timelapse, composite, slice_animation
  --view VIEW             2D view plane: xy, xz, yz (default: xy)
  --color-by COLOR        Color mode: clone_id, phenotype, lesion_id, driver_count
  --slice-axis AXIS       Slice axis: x, y, z (for slice_animation mode)
  --fps FPS               Frames per second (default: 5)
  --width WIDTH           Image width in pixels (default: 800)
  --height HEIGHT         Image height in pixels (default: 800)
  --global-bounds         Use consistent bounds across all frames
```

## Programmatic Usage

If your implementation exposes a helper, a convenient signature is:

```python
from pathlib import Path

def create_gif_from_run(
    run_dir: Path,
    mode: str = "2d",
    view: str = "xy",
    color_by: str = "clone_id",
    fps: int = 5,
) -> Path:
    """Render an animated GIF from a run directory. Implement this in your project."""
    ...

# Generate a 2D GIF
create_gif_from_run(
    run_dir=Path("outputs/demo-run"),
    mode="2d",
    view="xy",
    color_by="clone_id",
    fps=10,
)

# Generate a 3D rotating GIF
create_gif_from_run(
    run_dir=Path("outputs/demo-run"),
    mode="3d_rotation",
    color_by="clone_id",
    fps=15,
)
```

## Features

- **Growth curve overlay**: Mini growth curve in the corner with a red dot marking the current step
- **Stats overlay**: Shows living cell count, neutral/advantaged counts, clone count, lesion count
- **Color legend**: Brief legend showing what colors represent
- **Auto-scaling**: Automatically scales to fit the tumor bounds
- **Global bounds**: `--global-bounds` flag keeps consistent scale across all frames
- **Depth shading**: 3D views use depth-based shading for better spatial perception

## Requirements

- Python 3.10+
- Pillow (PIL) for image generation
- The simulation must have been run with `snapshot_interval=1` for per-step snapshots

## Output Files

The GIF generator reads from a simulation output directory containing:
- `spatial_snapshot_step_<N>.csv` — Cell positions and properties at each step
- `growth_curve.csv` — Growth statistics over time (for overlay)
