"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        '''
        Understand:
            - copyRandomList: [Node] -> [Node]
            - [[3, null], [7, 3], [4, 0], [5, 1]]
            - {
                3: [7, null]
                7: [4, 3]
                4: [5, 0]
                5: [null, 1]
            }
            - [1, null], [1, 2], [1,1]
        '''

        nodeMapToCopy = {}

        point1 = head

        while point1:
            nodeMapToCopy[point1] = Node(point1.val)
            point1 = point1.next
        
        for key in nodeMapToCopy:
            if key.next:
                nodeMapToCopy[key].next = nodeMapToCopy[key.next]
            else:
                nodeMapToCopy[key].next = None
            
            if key.random:
                nodeMapToCopy[key].random = nodeMapToCopy[key.random]
            else:
                nodeMapToCopy[key].random = None
        
        return nodeMapToCopy.get(head, None)


        
        