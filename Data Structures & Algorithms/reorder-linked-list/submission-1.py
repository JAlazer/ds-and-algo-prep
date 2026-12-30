# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        '''
        Understand:
            - reorderList: [linked list] -> None
            - given a linked list, reorder the list itself
        '''
        if not head:
            pass
        else:
            point = head
            nodes = []

            while point:
                nodes.append(point)
                point = point.next
            
            left = 0
            right = len(nodes)-1

            while left < right:
                nodes[left].next = nodes[right]
                left += 1

                nodes[right].next = nodes[left]
                right -= 1
            
            nodes[left].next = None
            return 

        