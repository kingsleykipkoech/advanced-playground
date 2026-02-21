import hashlib
from bisect import bisect, bisect_left

class ConsistentHashRing:
    """
    Implements a consistent hashing ring, typically used for distributed
    caching and database sharding.
    """
    def __init__(self, replicas=3, hash_fn=None):
        """
        :param replicas: The number of virtual nodes for each real node.
        :param hash_fn: Hashing function, defaults to md5.
        """
        self.replicas = replicas
        self.hash_fn = hash_fn or self._default_hash
        self.keys = []
        self.nodes = {}

    def _default_hash(self, key: str) -> int:
        return int(hashlib.md5(key.encode('utf-8')).hexdigest(), 16)

    def add_node(self, node: str) -> None:
        """
        Adds a real node to the ring, allocating `replicas` virtual nodes.
        """
        for i in range(self.replicas):
            virtual_node_key = f"{node}:{i}"
            hashed_key = self.hash_fn(virtual_node_key)
            self.nodes[hashed_key] = node
            # Maintain a sorted list of keys for efficient lookup
            bisect.insort(self.keys, hashed_key)

    def remove_node(self, node: str) -> None:
        """
        Removes a real node from the ring, deleting all its virtual nodes.
        """
        for i in range(self.replicas):
            virtual_node_key = f"{node}:{i}"
            hashed_key = self.hash_fn(virtual_node_key)
            if hashed_key in self.nodes:
                del self.nodes[hashed_key]
                self.keys.remove(hashed_key)

    def get_node(self, item: str) -> str:
        """
        Returns the node responsible for the given item.
        """
        if not self.keys:
            return None

        hashed_item = self.hash_fn(item)
        
        # Find the first virtual node key larger than the item's hashed value
        idx = bisect_left(self.keys, hashed_item)
        
        # If the item's hash is greater than the largest virtual node's hash,
        # wrap around to the first node in the ring.
        if idx == len(self.keys):
            idx = 0
            
        return self.nodes[self.keys[idx]]
