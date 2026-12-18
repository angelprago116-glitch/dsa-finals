# Municipality Route Finder
## Pambujan, Northern Samar — Python Graph Pathfinding Project

### 1. Project Description
Municipality Route Finder is a console-based Python application that models selected locations in Pambujan, Northern Samar as a graph. A user chooses a starting location, a destination, and an algorithm. The program displays a route when one can be found.

This is a simplified academic model. The barangay names are used as graph nodes, while the connections are sample edges created for demonstrating graph traversal. **The edges have not been verified as actual roads or turn-by-turn routes. Do not use this program for real-world navigation.**

### 2. Project Requirements
- At least 15 location nodes: included (25 nodes).
- Graph representation: adjacency list (dictionary of lists).
- Two algorithms written in Python: BFS and DFS.
- User selects start, destination, and algorithm.
- Route is printed from start to destination.
- Unknown locations and invalid menu choices are handled.
- Tests include successful searches and a disconnected graph with no route.

### 3. Locations
The model uses these barangay names in Pambujan:
- Poblacion Districts 1–8
- Cababto-an
- Cabari-an
- Camparanga
- Canjumadal
- Doña Anecita
- Ge-adgawan
- Geparayan
- Ginulgan
- San Ramon
- Manahao
- Senonogan
- Tula
- Inanahawan
- Igot
- Cagbigajo
- Ynaguingayan
- Sixto T. Balanguit, Sr.

The list contains more than the required 15 nodes. Barangay names should be checked against the municipality/PSGC list when preparing the final presentation.

### 4. Graph Representation
The graph is stored as a Python dictionary:
- A dictionary key represents a location (node).
- The list beside the key represents locations directly connected to it (edges).
- The graph is treated as undirected by listing each connection in both locations' neighbor lists.

Example:
```python
"Cababto-an": ["Poblacion District 1", "Camparanga", "Canjumadal"]
```
This means Cababto-an is connected to those three locations in this sample graph.

### 5. Algorithms
**Breadth-First Search (BFS)**
- Uses a queue (First In, First Out).
- Explores nearby locations first, level by level.
- Tracks visited locations to avoid repeating them.
- In an unweighted graph, BFS finds a route with the fewest edges.

**Depth-First Search (DFS)**
- Uses a stack (Last In, First Out).
- Explores one path deeply before trying another.
- Tracks visited locations.
- Finds a valid route if one exists, but does not guarantee the fewest edges.

Both algorithms are implemented directly in `main.py`; no pathfinding library is used.

### 6. How to Run
1. Install Python 3 if it is not already installed.
2. Extract the project ZIP file.
3. Open a terminal or command prompt in the extracted folder.
4. Run:
   ```bash
   python main.py
   ```
   On some computers, use `python3 main.py`.

### 7. How to Run the Tests
Run:
```bash
python -m unittest -v
```
The tests check BFS, DFS, a route from a location to itself, an unknown location, and a no-route case using a separate disconnected test graph.

### 8. Sample Demonstration
Example input:
- Starting location: Poblacion District 1
- Destination: Camparanga
- Algorithm: BFS

The program should display a valid route whose consecutive locations are connected in the graph. The exact route is determined by the neighbor order in the graph.

For the DFS demonstration, use the same start and destination and choose option 2. DFS may show a different valid route.

For an unsuccessful-search demonstration, the test file uses a separate disconnected graph containing Place A, Place B, and Place C. Place C has no connection to Place A, so both algorithms return no route.

### 9. Testing Summary
| Test | Expected result |
|---|---|
| BFS between connected locations | Route is returned |
| DFS between connected locations | Route is returned |
| Start equals destination | One-location route |
| Unknown starting location | Clear error message in app / None from algorithm |
| Disconnected test graph | No route (None) |

### 10. Assumptions and Limitations
- Each graph edge represents a direct connection in the sample model.
- All edges have equal cost; no distances or travel times are calculated.
- BFS minimizes the number of edges, not actual kilometers or travel time.
- DFS returns the first route it discovers.
- This is a learning project, not a live map or GPS application.
- The sample graph should be revised with locally verified road connections if the instructor expects a geographically accurate map.

### 11. Suggested Team Contributions (Four Members)
Fill in the actual names and work completed. Every member should make meaningful commits to the team's shared GitHub repository and understand the complete application.

| Member | Suggested responsibility | Actual contribution / commit |
|---|---|---|
| Member 1: Mykel Angelo Nacis | Graph and location data | Created a graph structure and added local data |
| Member 2: Jonel Aquino | BFS and DFS implementation | implemented BFS and DFS algorithms |
| Member 3: Angel Prago | Console input, output, and validation | Developed console input, output validation|
| Member 4: Maddex Lagrimas | Testing, README, and integration | Conducted testing and debugging |
| Member 5: Louie jay Gudgad | Redmi Documentation and Integration | Prepapred README documentation and integrated files |

### 12. Submission Checklist
- [ ] `main.py` included
- [ ] `test_project.py` included
- [ ] `README.md` included
- [ ] At least 15 nodes included
- [ ] BFS demonstration recorded
- [ ] DFS demonstration recorded
- [ ] No-route test explained or demonstrated
- [ ] Team contribution table completed with real work
- [ ] All five members made meaningful GitHub commits
- [ ] GitHub repository link submitted through the class submission method
