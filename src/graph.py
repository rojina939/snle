from heap import MinHeap, MaxHeap

class Graph:
    def __init__(self):
        self.adj = {}
        self.package_heap = MaxHeap()

    def add_node(self, node):
        if node not in self.adj:
            self.adj[node] = []

    def add_edge(self, src, dest, weight):
        self.add_node(src)
        self.add_node(dest)
        self.adj[src].append((dest, weight))

    def load_from_file(self, filepath):
        with open(filepath, "r") as file:
            lines = file.readlines()

        mode = None

        for line in lines:
            line = line.strip()

            if not line:
                continue

            if line == "NODES":
                mode = "nodes"
                continue
            elif line == "EDGES":
                mode = "edges"
                continue
            elif line == "PACKAGES":
                mode = "packages"
                continue

            if mode == "nodes":
                for n in line.split():
                    self.add_node(n)

            elif mode == "edges":
                parts = line.split()
                if len(parts) < 3:
                    continue
                self.add_edge(parts[0], parts[1], int(parts[2]))

            elif mode == "packages":
                parts = line.split()
                pkg_id = parts[0]
                priority = int(parts[1])
                destination = parts[2]
                weight = float(parts[3])

                self.package_heap.insert((pkg_id, priority, destination, weight))

    def summary(self):
        print("===== Network Summary =====")
        print("Nodes:", len(self.adj))
        print("Edges:", sum(len(v) for v in self.adj.values()))

    def dijkstra(self, start):
        dist = {node: float('inf') for node in self.adj}
        dist[start] = 0

        heap = MinHeap()
        heap.insert((start, 0))

        while heap.heap:
            node, cost = heap.extract_min()

            for neighbor, weight in self.adj[node]:
                new_cost = cost + weight
                if new_cost < dist[neighbor]:
                    dist[neighbor] = new_cost
                    heap.insert((neighbor, new_cost))

        return dist

    def detect_cycle(self):
        WHITE, GRAY, BLACK = 0, 1, 2
        color = {node: WHITE for node in self.adj}

        def dfs(node):
            color[node] = GRAY

            for neighbor, _ in self.adj[node]:
                if color[neighbor] == GRAY:
                    return True
                if color[neighbor] == WHITE and dfs(neighbor):
                    return True

            color[node] = BLACK
            return False

        for node in self.adj:
            if color[node] == WHITE:
                if dfs(node):
                    return True

        return False

    def dispatch_package(self):
        pkg = self.package_heap.extract_max()

        if pkg:
            print("===== DISPATCHED PACKAGE =====")
            print("ID:", pkg[0])
            print("Priority:", pkg[1])
            print("Destination:", pkg[2])
            print("Weight:", pkg[3])
        else:
            print("No packages left.")