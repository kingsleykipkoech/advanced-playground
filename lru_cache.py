class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    """
    O(1) Time complexity implementation of LRU Cache
    using a hash map and a doubly linked list.
    """
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        # dummy head and tail nodes to easily manage linked list operations
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node):
        """Removes a node from the linked list."""
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _add(self, node: Node):
        """Adds a node right after the head (most recently used)."""
        next_node = self.head.next
        
        self.head.next = node
        node.prev = self.head
        
        node.next = next_node
        next_node.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            # Move the accessed node to the front
            self._remove(node)
            self._add(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # Overwrite existing node and move it to the front
            node = self.cache[key]
            self._remove(node)
            node.value = value
            self._add(node)
        else:
            if len(self.cache) >= self.capacity:
                # Cache is full, evict the LRU item (right before tail)
                lru_node = self.tail.prev
                self._remove(lru_node)
                del self.cache[lru_node.key]
            
            # Create and add the new node
            new_node = Node(key, value)
            self.cache[key] = new_node
            self._add(new_node)
