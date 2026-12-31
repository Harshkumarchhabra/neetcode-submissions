"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldtonew={}
        def clone(nod):
            if nod in oldtonew:
                return oldtonew[nod]
            copy=Node(nod.val)
            oldtonew[nod]=copy
            for n in nod.neighbors:
                copy.neighbors.append(clone(n))
            return copy
        return clone(node) if node else None