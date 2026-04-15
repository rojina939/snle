# Smart Network Logistics Engine (SNLE)

## Author
Rojina Chapagain  
Student ID: 300215203

---

## How to Run
Open terminal and run:

python src/main.py

---

## Project Description
This project simulates a city-wide delivery network using graphs and data structures.  
Nodes represent depots or locations, and edges represent routes with weights (distance or cost).  

The system allows users to:
- Find shortest paths
- Detect cycles
- Dispatch packages based on priority
- Search and autocomplete depot names

---

## Modules and Data Structures

### graph.py
- Uses adjacency list (dictionary of lists)
- Implements Dijkstra’s Algorithm
- Implements DFS for cycle detection

### heap.py
- Implements MinHeap (for Dijkstra)
- Implements MaxHeap (for package dispatch)

### hashmap.py
- Custom HashMap using chaining
- Supports insert, search, delete, resizing

### trie.py
- Trie data structure for autocomplete
- Supports prefix-based search

### utils.py
- Helper functions (basic utilities)

### main.py
- CLI interface connecting all modules

---

## Complexity Analysis

### Dijkstra’s Algorithm
Time: O((V + E) log V)  
Space: O(V)

### Cycle Detection (DFS)
Time: O(V + E)  
Space: O(V)

### Heap Operations
Insert/Delete: O(log n)

### Trie Operations
Insert/Search: O(L)  
(L = length of string)

### HashMap
Insert/Search/Delete: O(1) average  
Resizing: O(n)

---

## Sample Run Output

===== Smart Network Logistics Engine =====  
1. Display Network Summary  
2. Find Shortest Path  
3. Detect Cycles  
4. Dispatch Package  
5. Autocomplete Depot Name  
6. Search Depot by Name  
7. Exit  

Enter choice: 1  
Nodes: 6  
Edges: 6  

Enter choice: 6  
Enter depot name: DepotA  
Found: Depot info  

