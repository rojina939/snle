from graph import Graph
from trie import Trie
from utils import print_header
from hashmap import HashMap

g = Graph()
g.load_from_file("data/network.txt")

hmap = HashMap()

for node in g.adj:
    hmap.insert(node, "Depot info")

trie = Trie()
for node in g.adj:
    trie.insert(node)

while True:
    print("\n===== Smart Network Logistics Engine =====")
    print("1. Display Network Summary")
    print("2. Find Shortest Path")
    print("3. Detect Cycles")
    print("4. Dispatch Package")
    print("5. Autocomplete Depot Name")
    print("6. Search Depot by Name")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        g.summary()

    elif choice == "2":
        start = input("Enter start: ").strip()

        if start not in g.adj:
            print("Invalid node. Try again.")
        else:
            print(g.dijkstra(start))

    elif choice == "3":
        print("Cycle Exists:", g.detect_cycle())

    elif choice == "4":
        g.dispatch_package()

    elif choice == "5":
        prefix = input("Enter prefix: ")
        print("Matches:", trie.autocomplete(prefix))

    elif choice == "6":
        name = input("Enter depot name: ")
        result = hmap.get(name)

        if result:
            print("Found:", result)
        else:
            print("Depot not found")

    elif choice == "7":
        break

    else:
        print("Invalid choice")