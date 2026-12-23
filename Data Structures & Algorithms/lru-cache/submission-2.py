class Node:
    def __init__(self, key=None, val=0, prev=None, nxt=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.nxt = nxt

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.curCap = 0
        self.cache = {}
        self.dummyHead = Node()
        self.dummyTail = Node()

        self.dummyHead.nxt = self.dummyTail
        self.dummyTail.prev = self.dummyHead
    
    def updateNode(self, node: Node) -> None:
        # update previous and next node
        prev = node.prev
        nxt = node.nxt
        prev.nxt = nxt
        nxt.prev = prev

    def moveToFront(self, node: Node) -> None:
        nxt = self.dummyHead.nxt
        self.dummyHead.nxt = node
        node.prev = self.dummyHead
        node.nxt = nxt
        nxt.prev = node
    
    def removeFromBack(self) -> Node:
        node = self.dummyTail.prev
        prev = node.prev
        nxt = self.dummyTail
        prev.nxt = nxt
        nxt.prev = prev
        return node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]

        if node.prev != self.dummyHead:
            self.updateNode(node)
            self.moveToFront(node)

        return node.val

    def put(self, key: int, value: int) -> None:
        # update node
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.updateNode(node)
            self.moveToFront(node)
            return

        # add node
        node = Node(key, value)
        self.cache[key] = node
        self.moveToFront(node)
        self.curCap += 1

        if self.curCap > self.capacity:
            lruNode = self.removeFromBack()
            del self.cache[lruNode.key]
            self.curCap -= 1
        