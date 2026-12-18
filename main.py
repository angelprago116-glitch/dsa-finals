"""
Municipality Route Finder
A beginner-friendly console project using BFS and DFS.
Area modeled: selected barangays of Pambujan, Northern Samar.

NOTE:
The barangay names are real place names, but the connections below are
an illustrative classroom graph, not verified road directions.
"""

from collections import deque

# Graph represented as an adjacency list.
# Each key is a location; its list contains directly connected locations.
GRAPH = {
    "Poblacion District 1": [
        "Poblacion District 2", "Poblacion District 4", "Cababto-an"
    ],
    "Poblacion District 2": [
        "Poblacion District 1", "Poblacion District 3", "Poblacion District 5"
    ],
    "Poblacion District 3": [
        "Poblacion District 2", "Poblacion District 4", "Poblacion District 6"
    ],
    "Poblacion District 4": [
        "Poblacion District 1", "Poblacion District 3", "Poblacion District 7"
    ],
    "Poblacion District 5": [
        "Poblacion District 2", "Poblacion District 6", "Poblacion District 8"
    ],
    "Poblacion District 6": [
        "Poblacion District 3", "Poblacion District 5", "Camparanga"
    ],
    "Poblacion District 7": [
        "Poblacion District 4", "Poblacion District 8", "Doña Anecita"
    ],
    "Poblacion District 8": [
        "Poblacion District 5", "Poblacion District 7", "Cabari-an"
    ],
    "Cababto-an": [
        "Poblacion District 1", "Camparanga", "Canjumadal"
    ],
    "Cabari-an": [
        "Poblacion District 8", "San Ramon", "Manahao"
    ],
    "Camparanga": [
        "Poblacion District 6", "Cababto-an", "Doña Anecita"
    ],
    "Canjumadal": [
        "Cababto-an", "Ge-adgawan", "Geparayan"
    ],
    "Doña Anecita": [
        "Poblacion District 7", "Camparanga", "Ginulgan"
    ],
    "San Ramon": [
        "Cabari-an", "Senonogan", "Tula"
    ],
    "Manahao": [
        "Cabari-an", "Inanahawan", "Igot"
    ],
    "Ge-adgawan": [
        "Canjumadal", "Cagbigajo"
    ],
    "Geparayan": [
        "Canjumadal", "Ginulgan"
    ],
    "Ginulgan": [
        "Doña Anecita", "Geparayan"
    ],
    "Senonogan": [
        "San Ramon", "Ynaguingayan"
    ],
    "Tula": [
        "San Ramon", "Sixto T. Balanguit, Sr."
    ],
    "Inanahawan": [
        "Manahao", "Igot"
    ],
    "Igot": [
        "Manahao", "Inanahawan"
    ],
    "Cagbigajo": [
        "Ge-adgawan"
    ],
    "Ynaguingayan": [
        "Senonogan"
    ],
    "Sixto T. Balanguit, Sr.": [
        "Tula"
    ],
}


def breadth_first_search(graph, start, destination):
    """Return a route with the fewest edges, or None if no route exists."""
    if start not in graph or destination not in graph:
        return None

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == destination:
            return path

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                queue.append(new_path)

    return None


def depth_first_search(graph, start, destination):
    """Return the first route found by DFS, or None if no route exists."""
    if start not in graph or destination not in graph:
        return None

    stack = [[start]]
    visited = set()

    while stack:
        path = stack.pop()
        current = path[-1]

        if current == destination:
            return path

        if current not in visited:
            visited.add(current)

            # Reverse keeps the displayed exploration order consistent
            # with the order of neighbors in GRAPH.
            for neighbor in reversed(graph[current]):
                if neighbor not in visited:
                    stack.append(path + [neighbor])

    return None


def display_locations(graph):
    """Print all available locations in alphabetical order."""
    print("\nAVAILABLE LOCATIONS")
    print("-" * 30)
    for number, location in enumerate(sorted(graph), start=1):
        print(f"{number:2}. {location}")


def get_location(prompt, graph):
    """Ask for a location and validate the user's input."""
    location = input(prompt).strip()

    # Case-insensitive matching makes input easier for users.
    for known_location in graph:
        if location.casefold() == known_location.casefold():
            return known_location

    print("Error: Location not found. Please choose a name from the list.")
    return None


def main():
    print("=" * 55)
    print("       MUNICIPALITY ROUTE FINDER")
    print("       Pambujan, Northern Samar")
    print("=" * 55)
    print("This is a simplified academic graph, not a live road map.")

    while True:
        display_locations(GRAPH)

        start = get_location("\nEnter starting location (Point A): ", GRAPH)
        if start is None:
            continue

        destination = get_location("Enter destination (Point B): ", GRAPH)
        if destination is None:
            continue

        print("\nCHOOSE AN ALGORITHM")
        print("1. Breadth-First Search (BFS)")
        print("2. Depth-First Search (DFS)")
        choice = input("Enter your choice (1 or 2): ").strip()

        if choice == "1":
            route = breadth_first_search(GRAPH, start, destination)
            algorithm = "BFS"
        elif choice == "2":
            route = depth_first_search(GRAPH, start, destination)
            algorithm = "DFS"
        else:
            print("Invalid choice. Please enter 1 or 2.")
            continue

        print(f"\n{algorithm} RESULT")
        print("-" * 30)

        if route:
            print("Route found:")
            print(" -> ".join(route))
            print(f"Number of road connections (edges): {len(route) - 1}")
            if algorithm == "BFS":
                print("BFS returns a route with the fewest edges in this graph.")
            else:
                print("DFS returns a valid route, but it may not be the shortest.")
        else:
            print("No route exists between the selected locations.")

        again = input("\nFind another route? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for using Municipality Route Finder!")
            break


if __name__ == "__main__":
    main()
