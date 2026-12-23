"""Compare Dijkstra and A* on random mazes, without opening a window.

Both find a shortest path (on a perfect maze there is exactly one), so the
interesting number is how many cells each one has to explore to find it.

    python benchmark.py                       # 25 mazes, 25x25
    python benchmark.py --size 40 --trials 50 --seed 7
"""

from __future__ import annotations

import argparse
import statistics

from astar import astar
from dijkstra import dijkstra
from maze import Maze


def trial(width: int, height: int):
    maze = Maze.generate(width, height)
    graph = maze.to_graph()
    start, end = (0, 0), (width - 1, height - 1)
    results = {}
    for name, solve in (("dijkstra", dijkstra), ("a*", astar)):
        path, visited = solve(graph, start, end)
        results[name] = {"path": len(path), "explored": len(visited)}
    return results


def run(width: int, height: int, trials: int, seed: int):
    import random
    random.seed(seed)
    rows = [trial(width, height) for _ in range(trials)]
    summary = {}
    for name in ("dijkstra", "a*"):
        summary[name] = {
            "path": statistics.fmean(r[name]["path"] for r in rows),
            "explored": statistics.fmean(r[name]["explored"] for r in rows),
        }
    return summary


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--size", type=int, default=25, help="maze is SIZE x SIZE")
    parser.add_argument("--trials", type=int, default=25)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args(argv)

    summary = run(args.size, args.size, args.trials, args.seed)
    print(f"{args.size}x{args.size} maze, mean of {args.trials} runs\n")
    print(f"{'algorithm':<10}{'path length':>14}{'cells explored':>18}")
    for name, row in summary.items():
        print(f"{name:<10}{row['path']:>14.1f}{row['explored']:>18.1f}")

    d, a = summary["dijkstra"]["explored"], summary["a*"]["explored"]
    if d:
        print(f"\nA* explores {100 * (1 - a / d):.0f}% fewer cells for the same shortest path.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
