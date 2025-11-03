"""visualize_max_area.py
Interactive/animated visualization for the "Container With Most Water" (two pointers).

Usage:
    python visualize_max_area.py

Optional: pass a list of heights (comma separated) or rely on built-in sample.

This script uses matplotlib.animation.FuncAnimation to animate pointer movement,
highlight the current container area and show the running maximum.
"""

from typing import List, Tuple
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation
import random
import argparse


def max_area_with_steps(height: List[int]) -> Tuple[int, List[Tuple[int,int,int,int]]]:
    """Compute max area and capture states for visualization.

    Returns:
        max_water: int
        steps: list of tuples (left, right, current_area, max_so_far)
    """
    if len(height) < 2:
        return 0, []

    left, right = 0, len(height) - 1
    max_water = 0
    steps = []

    while left < right:
        width = right - left
        current_height = min(height[left], height[right])
        current_area = width * current_height
        max_water = max(max_water, current_area)
        steps.append((left, right, current_area, max_water))

        # move smaller pointer
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water, steps


def visualize_max_area(height: List[int], interval: int = 500, save: str = None):
    """Animate the two-pointer algorithm over the given heights.

    Args:
        height: list of integers representing heights.
        interval: milliseconds between frames.
        save: optional filepath to save the animation (mp4 or gif) — requires ffmpeg or imagemagick.
    """
    max_val, steps = max_area_with_steps(height)
    if not steps:
        print("Need at least two heights to visualize.")
        return

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(range(len(height)), height, color="#5B9BD5")

    # Rectangle to show the current container area
    rect = patches.Rectangle((0, 0), 0, 0, linewidth=1, edgecolor='orange', facecolor='orange', alpha=0.3)
    ax.add_patch(rect)

    title = ax.text(0.5, 1.05, "", transform=ax.transAxes, ha="center", fontsize=12)
    ax.set_xlabel("Index")
    ax.set_ylabel("Height")
    ax.set_title("Container With Most Water — Two Pointers Visualization")
    ax.set_xlim(-0.5, len(height) - 0.5)
    ax.set_ylim(0, max(height) * 1.15)

    # Colors for left / right pointers
    left_color = "#D9534F"   # red
    right_color = "#77DD77"  # green
    default_color = "#5B9BD5"

    def init():
        for b in bars:
            b.set_color(default_color)
        rect.set_width(0)
        title.set_text("")
        return [*bars, rect, title]

    def update(i):
        left, right, cur_area, max_so_far = steps[i]

        # Reset colors
        for idx, b in enumerate(bars):
            b.set_color(default_color)

        # Color pointers
        bars[left].set_color(left_color)
        bars[right].set_color(right_color)

        # Update rectangle to represent area: bottom-left x = left, width = right-left, height = min(h[left], h[right])
        x = left
        w = right - left
        hrect = min(height[left], height[right])
        rect.set_xy((x - 0.0, 0))
        rect.set_width(w + 0.0)
        rect.set_height(hrect)

        title.set_text(f"step {i+1}/{len(steps)} — left={left}, right={right} — current area={cur_area} — max={max_so_far}")
        return [*bars, rect, title]

    ani = animation.FuncAnimation(fig, update, frames=len(steps), init_func=init, interval=interval, blit=False, repeat=False)

    if save:
        # Try to save — user must have ffmpeg or imagemagick installed
        print(f"Saving animation to {save} — this may require ffmpeg/imagemagick on your PATH")
        ani.save(save)
    else:
        plt.show()


def parse_heights(s: str) -> List[int]:
    parts = [p.strip() for p in s.split(',') if p.strip()]
    return [int(x) for x in parts]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Visualize Container With Most Water (two pointers)')
    parser.add_argument('--heights', '-h', type=str, help='Comma-separated heights, e.g. "1,8,6,2,5,4,8,3,7"')
    parser.add_argument('--interval', '-i', type=int, default=600, help='Milliseconds between frames')
    parser.add_argument('--save', '-s', type=str, default=None, help='Optional output file (mp4 or gif)')
    args = parser.parse_args()

    if args.heights:
        heights = parse_heights(args.heights)
    else:
        # Sample data — random but reproducible seed
        random.seed(42)
        heights = [random.randint(1, 15) for _ in range(10)]
        print("Using sample heights:", heights)

    visualize_max_area(heights, interval=args.interval, save=args.save)
