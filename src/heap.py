
class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, item):
        self.heap.append(item)
        self._heapify_up(len(self.heap) - 1)

    def extract_min(self):
        if not self.heap:
            return None

        self._swap(0, len(self.heap) - 1)
        min_item = self.heap.pop()
        self._heapify_down(0)
        return min_item

    def _heapify_up(self, i):
        parent = (i - 1) // 2
        if i > 0 and self.heap[i][1] < self.heap[parent][1]:
            self._swap(i, parent)
            self._heapify_up(parent)

    def _heapify_down(self, i):
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < len(self.heap) and self.heap[left][1] < self.heap[smallest][1]:
            smallest = left

        if right < len(self.heap) and self.heap[right][1] < self.heap[smallest][1]:
            smallest = right

        if smallest != i:
            self._swap(i, smallest)
            self._heapify_down(smallest)

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]



class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, item):
        self.heap.append(item)
        self._heapify_up(len(self.heap) - 1)

    def extract_max(self):
        if not self.heap:
            return None

        self._swap(0, len(self.heap) - 1)
        max_item = self.heap.pop()
        self._heapify_down(0)
        return max_item

    def _heapify_up(self, i):
        parent = (i - 1) // 2
        if i > 0 and self.heap[i][1] > self.heap[parent][1]:
            self._swap(i, parent)
            self._heapify_up(parent)

    def _heapify_down(self, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < len(self.heap) and self.heap[left][1] > self.heap[largest][1]:
            largest = left

        if right < len(self.heap) and self.heap[right][1] > self.heap[largest][1]:
            largest = right

        if largest != i:
            self._swap(i, largest)
            self._heapify_down(largest)

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]