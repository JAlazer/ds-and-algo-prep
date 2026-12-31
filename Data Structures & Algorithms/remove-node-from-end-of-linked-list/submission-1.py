# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(seld, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        
        while curr:
            temp = curr.next
            curr.next = prev

            prev = curr
            curr = temp
        
        return prev

    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        '''
        Understand:
            - removeNthFromEnd: [linkd list] [int] -> [linked list]
            - given linked list, remove the the nth node from the END of the list
            - exs:
                - head: 1->2->None, n = 1;
                    - reverse head: 2->1->None, count=1
                    - if count = n:
                        - prev.next = curr.next
                    
        '''

        reversedHead = self.reverseList(head)
        
        # prev is now the head of the reversed list
        count = 1

        dummy = ListNode(-1, reversedHead)
        point = dummy

        while count != n:
            reversedHead = reversedHead.next
            point = point.next
            count += 1
        
        point.next = reversedHead.next
        reversedHead = None

        fixedList = self.reverseList(dummy.next)

        return fixedList





