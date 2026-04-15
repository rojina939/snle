from hashmap import HashMap

h = HashMap()

h.insert("DepotA", "Location1")
h.insert("DepotB", "Location2")

print("DepotA:", h.get("DepotA"))
print("DepotB:", h.get("DepotB"))

h.delete("DepotA")
print("After delete DepotA:", h.get("DepotA"))