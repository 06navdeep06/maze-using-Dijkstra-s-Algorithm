import random
import unittest

from astar import astar, heuristic
from dijkstra import dijkstra
from maze import Maze


def contiguous(path, graph):
    return all(b in graph[a] for a, b in zip(path, path[1:]))


class Pathfinding(unittest.TestCase):
    def setUp(self):
        random.seed(42)
        self.maze = Maze.generate(15, 15)
        self.graph = self.maze.to_graph()
        self.start, self.end = (0, 0), (14, 14)

    def test_both_find_a_valid_path(self):
        for solve in (dijkstra, astar):
            path, _ = solve(self.graph, self.start, self.end)
            self.assertTrue(path, solve.__name__)
            self.assertEqual((path[0], path[-1]), (self.start, self.end))
            self.assertTrue(contiguous(path, self.graph), solve.__name__)

    def test_shortest_path_length_agrees(self):
        # On a perfect maze there is one path, so the two must match exactly.
        d, _ = dijkstra(self.graph, self.start, self.end)
        a, _ = astar(self.graph, self.start, self.end)
        self.assertEqual(len(d), len(a))

    def test_astar_explores_no_more_than_dijkstra(self):
        total_d = total_a = 0
        for _ in range(10):
            maze = Maze.generate(20, 20)
            graph = maze.to_graph()
            _, dv = dijkstra(graph, (0, 0), (19, 19))
            _, av = astar(graph, (0, 0), (19, 19))
            total_d += len(dv)
            total_a += len(av)
        self.assertLessEqual(total_a, total_d)

    def test_no_path_returns_empty(self):
        # A node with no edges cannot reach anything.
        graph = {(0, 0): [], (1, 1): []}
        self.assertEqual(dijkstra(graph, (0, 0), (1, 1))[0], [])
        self.assertEqual(astar(graph, (0, 0), (1, 1))[0], [])

    def test_heuristic_is_manhattan_distance(self):
        self.assertEqual(heuristic((0, 0), (3, 4)), 7)
        self.assertEqual(heuristic((2, 2), (2, 2)), 0)


class Generation(unittest.TestCase):
    def test_every_cell_is_reachable(self):
        random.seed(0)
        maze = Maze.generate(12, 12)
        graph = maze.to_graph()
        seen = {(0, 0)}
        stack = [(0, 0)]
        while stack:
            for nb in graph[stack.pop()]:
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        self.assertEqual(len(seen), 12 * 12)  # a perfect maze connects everything


if __name__ == "__main__":
    unittest.main()
