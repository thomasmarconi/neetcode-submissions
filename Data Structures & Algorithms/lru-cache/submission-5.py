class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        self.lru_queue = []

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        if key in self.lru_queue:
            self.lru_queue.remove(key)
        elif len(self.lru_queue) >= self.cap:
            self.lru_queue.pop(0)
        self.lru_queue.append(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache or len(self.cache.keys()) < self.cap:
            self.cache[key] = value
            if key in self.lru_queue:
                self.lru_queue.remove(key)
            elif len(self.lru_queue) >= self.cap:
                self.lru_queue.pop(0)
            self.lru_queue.append(key)
        else:
            # kick out the lru
            lru = self.lru_queue[0]
            self.lru_queue.pop(0)
            if lru in self.cache:
                del self.cache[lru]
            # add key/value to cache
            self.cache[key] = value
            self.lru_queue.append(key)         