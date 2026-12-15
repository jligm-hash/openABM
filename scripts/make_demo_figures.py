#!/usr/bin/env python3
"""Generate original demo visuals for the openABM documentation.

This is a compact, self-contained illustrative model used only to produce
documentation images. It follows the spirit of docs/SIMULATION_LOOP.md
(discrete steps, division, death, mutation, lineage tracking) but is not a
validated simulator and is not intended for research use.

Outputs (under assets/demos/):
  - lineage_growth.gif   : 3D growth timelapse colored by lineage/clone
  - mutation_growth.gif  : 3D growth timelapse colored by mutation count
  - lineage_growth.png   : final-frame still, lineage-colored
  - mutation_growth.png  : final-frame still, mutation-colored

Requirements: numpy, matplotlib, Pillow.
Run from the repository root:
    python3 scripts/make_demo_figures.py
"""

from __future__ import annotations

import colorsys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# ----------------------------------------------------------------------------
# Demo parameters (illustrative only)
# ----------------------------------------------------------------------------
SEED = 1
MAX_CELLS = 3200
MAX_STEPS = 140
P_BIRTH = 0.24
P_DEATH = 0.015
P_MIGRATE = 0.02
P_DRIVER = 0.008
SELECTION_COEFFICIENT = 0.35
PASSENGER_RATE = 0.35
SNAPSHOT_FRAMES = 60

BG = "#fbfaf7"
INK = "#1b1f23"
MUTED = "#5c6670"

OUT_DIR = Path("assets/demos")


def neighbors_26(x: int, y: int, z: int):
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                if dx == 0 and dy == 0 and dz == 0:
                    continue
                yield (x + dx, y + dy, z + dz)


def simulate():
    rng = np.random.default_rng(SEED)

    # cell state arrays; index = cell id
    pos = [(0, 0, 0)]
    lineage = [0]
    driver = [0]
    passenger = [0]
    alive = [True]
    occupancy = {(0, 0, 0): 0}
    next_lineage = 1

    snapshots = []

    def snapshot(step):
        idx = np.flatnonzero(alive)
        arr = np.array([pos[i] for i in idx], dtype=np.int16)
        lin = np.array([lineage[i] for i in idx], dtype=np.int16)
        mut = np.array([driver[i] + passenger[i] for i in idx], dtype=np.int16)
        snapshots.append(
            {
                "step": step,
                "cid": idx.astype(np.int32),
                "xyz": arr,
                "lineage": lin,
                "mutation": mut,
                "n_lineages": int(len(np.unique(lin))),
            }
        )

    snapshot(0)

    for step in range(1, MAX_STEPS + 1):
        active = np.flatnonzero(alive)
        order = rng.permutation(active)

        for i in order:
            if not alive[i]:
                continue

            x, y, z = pos[i]

            # death
            if rng.random() < P_DEATH:
                alive[i] = False
                occupancy.pop((x, y, z), None)
                continue

            # division (cells with a driver mutation divide slightly faster)
            birth_prob = P_BIRTH * (
                1.0 + SELECTION_COEFFICIENT if driver[i] > 0 else 1.0
            )
            if rng.random() < birth_prob:
                candidates = [p for p in neighbors_26(x, y, z) if p not in occupancy]
                if candidates:
                    target = candidates[int(rng.integers(len(candidates)))]
                    new_lineage = lineage[i]
                    new_driver = driver[i]
                    if rng.random() < P_DRIVER:
                        new_lineage = next_lineage
                        next_lineage += 1
                        new_driver += 1
                    new_passenger = passenger[i] + int(
                        rng.poisson(PASSENGER_RATE)
                    )
                    j = len(pos)
                    pos.append(target)
                    lineage.append(new_lineage)
                    driver.append(new_driver)
                    passenger.append(new_passenger)
                    alive.append(True)
                    occupancy[target] = j

            # migration
            if rng.random() < P_MIGRATE:
                candidates = [p for p in neighbors_26(x, y, z) if p not in occupancy]
                if candidates:
                    target = candidates[int(rng.integers(len(candidates)))]
                    occupancy.pop((x, y, z), None)
                    pos[i] = target
                    occupancy[target] = i

        snapshot(step)
        if sum(alive) >= MAX_CELLS:
            break

    return snapshots


def lineage_palette(n_lineages: int):
    """Deterministic, well-separated colors per lineage ID."""
    palette = {}
    for lin in range(n_lineages + 1):
        hue = (lin * 0.61803398875 + 0.55) % 1.0
        sat = 0.72
        val = 0.86
        palette[lin] = colorsys.hsv_to_rgb(hue, sat, val)
    return palette


def pick_frames(snapshots, max_frames: int):
    if len(snapshots) <= max_frames:
        return snapshots
    idx = np.linspace(0, len(snapshots) - 1, max_frames).round().astype(int)
    return [snapshots[i] for i in idx]


def render_gif(snapshots, out_path: Path, mode: str):
    frames = pick_frames(snapshots, SNAPSHOT_FRAMES)
    final = snapshots[-1]
    max_v = max(int(s["mutation"].max()) for s in snapshots)

    # consistent bounds across frames
    xyz_final = final["xyz"]
    extent = max(1, int(np.abs(xyz_final).max()) + 1)
    palette = lineage_palette(max(int(s["lineage"].max()) for s in snapshots))
    # stable per-cell visual jitter so the lattice reads as an organic cloud
    n_cells = max(int(s["cid"].max()) for s in snapshots) + 1
    jitter = np.random.default_rng(SEED + 99).uniform(-0.14, 0.14, size=(n_cells, 3))

    images = []
    for k, snap in enumerate(frames):
        xyz = snap["xyz"].astype(float) + jitter[snap["cid"]]
        fig = plt.figure(figsize=(6.4, 6.4), dpi=110, facecolor=BG)
        if mode == "mutation":
            ax = fig.add_axes([0.0, 0.02, 0.85, 0.92], projection="3d")
        else:
            ax = fig.add_axes([0.0, 0.02, 1.0, 0.92], projection="3d")
        ax.set_facecolor(BG)
        ax.set_box_aspect((1, 1, 1), zoom=1.28)
        ax.view_init(elev=20, azim=35 + k * 3.2)

        if mode == "lineage":
            cols = [palette[int(l)] for l in snap["lineage"]]
            ax.scatter(
                xyz[:, 0], xyz[:, 1], xyz[:, 2],
                c=cols, s=7, alpha=0.90, depthshade=False, linewidths=0,
            )
            label = "color = lineage / clone"
        else:
            sc = ax.scatter(
                xyz[:, 0], xyz[:, 1], xyz[:, 2],
                c=snap["mutation"], cmap="viridis", vmin=0, vmax=max_v,
                s=7, alpha=0.92, depthshade=False, linewidths=0,
            )
            label = "color = mutation count"

        # clean 3D axes
        for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
            axis.set_ticks([])
            axis.set_pane_color((1, 1, 1, 0))
            axis.line.set_color((0, 0, 0, 0))
        ax.grid(False)
        ax.set_xlim(-extent, extent)
        ax.set_ylim(-extent, extent)
        ax.set_zlim(-extent, extent)

        ax.text2D(
            0.02, 0.97, "openABM demo",
            transform=ax.transAxes, va="top", ha="left",
            fontsize=11, fontweight="bold", color=INK,
        )
        ax.text2D(
            0.02, 0.925, label,
            transform=ax.transAxes, va="top", ha="left",
            fontsize=9.5, color=MUTED,
        )
        ax.text2D(
            0.98, 0.97,
            f"step {snap['step']}  ·  {len(xyz):,} cells  ·  {snap['n_lineages']} lineages",
            transform=ax.transAxes, va="top", ha="right",
            fontsize=9, color=MUTED,
        )

        if mode == "mutation":
            cax = fig.add_axes([0.885, 0.28, 0.022, 0.42])
            cb = fig.colorbar(sc, cax=cax)
            cb.ax.tick_params(labelsize=8, colors=MUTED)
            cb.outline.set_visible(False)
            cb.set_label("mutation count", fontsize=8.5, color=MUTED)

        fig.canvas.draw()
        rgba = np.asarray(fig.canvas.buffer_rgba())
        img = Image.fromarray(rgba).convert("RGB")
        images.append(img)
        if k == len(frames) - 1:
            img.save(out_path.with_suffix(".png"), optimize=True)
        plt.close(fig)

    # quantize frames for smaller GIFs
    quantized = [im.convert("P", palette=Image.ADAPTIVE, colors=128) for im in images]
    quantized[0].save(
        out_path,
        save_all=True,
        append_images=quantized[1:],
        duration=180,
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(f"wrote {out_path} ({out_path.stat().st_size / 1024:.0f} KB), {len(images)} frames")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    snapshots = simulate()
    print(
        f"simulated {len(snapshots)} snapshots; final "
        f"{len(snapshots[-1]['xyz'])} cells, "
        f"{snapshots[-1]['n_lineages']} lineages, "
        f"max mutation {int(snapshots[-1]['mutation'].max())}"
    )
    render_gif(snapshots, OUT_DIR / "lineage_growth.gif", "lineage")
    render_gif(snapshots, OUT_DIR / "mutation_growth.gif", "mutation")


if __name__ == "__main__":
    main()
