class HashMap:
    def __init__(self, size=10):
        self.size = size
        self.map = [[] for _ in range(size)]
        self.count = 0

    def _hash(self, key):
        return sum(ord(c) for c in key) % self.size

    def _load_factor(self):
        return self.count / self.size

    def _resize(self):
        old_map = self.map
        self.size *= 2
        self.map = [[] for _ in range(self.size)]
        self.count = 0

        for bucket in old_map:
            for k, v in bucket:
                self.insert(k, v)

    def insert(self, key, value):
        if self._load_factor() > 0.7:
            self._resize()

        index = self._hash(key)
        bucket = self.map[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.count += 1

    def get(self, key):
        index = self._hash(key)
        bucket = self.map[index]

        for k, v in bucket:
            if k == key:
                return v
        return None

    def delete(self, key):
        index = self._hash(key)
        bucket = self.map[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.count -= 1
                return True
        return False