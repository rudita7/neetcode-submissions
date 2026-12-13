class Node:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
       self.left = Node()
       self.right = Node()
       self.left.next = self.right
       self.right.prev = self.left
       self.pos = {}
       self.capacity = capacity
    def get(self, key: int) -> int:
            if key in self.pos:
                node = self.pos[key]
                prv = node.prev
                nxt = node.next
                prv.next = nxt
                nxt.prev = prv
                nxt2 = self.left.next
                node.prev = self.left
                node.next = self.left.next
                self.left.next = node
                nxt2.prev = node
                return node.value
            else:
                return -1

    def put(self, key: int, value: int) -> None:
        if key in self.pos:
            node = self.pos[key]
            node.value = value
            prv = node.prev
            nxt = node.next
            prv.next = nxt
            nxt.prev = prv
        else:
            node = Node(key=key, value=value)
        nxt2 = self.left.next
        node.prev = self.left
        node.next = nxt2
        nxt2.prev = node
        self.left.next = node
        self.pos[key] = node
        if len(self.pos) > self.capacity:
            lru = self.right.prev
            del self.pos[lru.key]
            prv = lru.prev
            self.right.prev = prv
            prv.next = self.right
            lru.next = None
            lru.prev = None
            

        
