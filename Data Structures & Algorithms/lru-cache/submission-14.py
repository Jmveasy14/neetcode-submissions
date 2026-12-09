class Node:
    def __init__(self, key = 0, value =0):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.size = capacity
        self.cache = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def addToFront(self,node):
        first = self.head.next
        node.prev = self.head
        first.prev = node
        node.next = first
        self.head.next = node
        

    def remove(self,node):
        #head -  node - tail
        #head - tail
        node.prev.next = node.next
        node.next.prev = node.prev

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.addToFront(node)
            return node.value
        
        return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.remove(node)
            self.addToFront(node)
            return
        
        node = Node(key,value)
        self.cache[key] = node
        self.addToFront(node)
        
        if len(self.cache) > self.size:
            lru = self.tail.prev
            self.remove(lru)
            del self.cache[lru.key]
        
        
        
