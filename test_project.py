"""Basic tests for the Municipality Route Finder algorithms."""

import unittest
from main import GRAPH, breadth_first_search, depth_first_search


class RouteFinderTests(unittest.TestCase):

    def test_bfs_finds_route(self):
        route = breadth_first_search(
            GRAPH, "Poblacion District 1", "Cagbigajo"
        )
        self.assertIsNotNone(route)
        self.assertEqual(route[0], "Poblacion District 1")
        self.assertEqual(route[-1], "Cagbigajo")
        self.assertTrue(all(
            route[i + 1] in GRAPH[route[i]]
            for i in range(len(route) - 1)
        ))

    def test_dfs_finds_route(self):
        route = depth_first_search(
            GRAPH, "Poblacion District 1", "Cagbigajo"
        )
        self.assertIsNotNone(route)
        self.assertEqual(route[0], "Poblacion District 1")
        self.assertEqual(route[-1], "Cagbigajo")
        self.assertTrue(all(
            route[i + 1] in GRAPH[route[i]]
            for i in range(len(route) - 1)
        ))

    def test_same_start_and_destination(self):
        route = breadth_first_search(
            GRAPH, "Tula", "Tula"
        )
        self.assertEqual(route, ["Tula"])

    def test_unknown_location(self):
        self.assertIsNone(
            breadth_first_search(GRAPH, "Unknown Place", "Tula")
        )

    def test_no_route_in_disconnected_graph(self):
        # Separate small graph used only to test the no-route condition.
        disconnected_graph = {
            "Place A": ["Place B"],
            "Place B": ["Place A"],
            "Place C": []
        }
        self.assertIsNone(
            breadth_first_search(disconnected_graph, "Place A", "Place C")
        )
        self.assertIsNone(
            depth_first_search(disconnected_graph, "Place A", "Place C")
        )


if __name__ == "__main__":
    unittest.main()
