# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        '''
        Understand:
            - reverseList: [Linked List of ints] -> [Linked list]
            - given a linked list of inst, return the reversed list
            - exs:
                - head=(0, None) -> (0, None)
                - head=(0, (1, None)) -> (1, (0, None))
                    - point = head
                    - head = None
                    - while point.next:
                        - head = ListNode(point.val, head) 
                        - point = point.next
                - head=0 -> 1 -> 2 -> 3 -> None
                    - point = head
                    - head = None
                    - point.next -> head = (0, None)
                    - point = 1, point.next -> head = (1, (0, None))
                    - point = 2, point.next -> head = (2, (1, (0 None)))
        '''
        point = head

        head = None

        while point:
            head = ListNode(point.val, head)
            point = point.next
        
        return head