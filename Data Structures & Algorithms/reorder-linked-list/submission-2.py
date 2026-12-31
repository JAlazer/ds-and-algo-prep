# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        '''
        Understand:
            - Slow, fast pointer, will end up with slow pointer at end of list 
            - 2 -> 4 -> 6 -> 8 -> None
            - after fast reaches end, slow will be at 6
            - point1 will point towards the begining half of the linked list
            - point2 will make it so that slow is reversed
            - reversing:
                - 6 -> 8 -> None --> None <- 6 <- 8
                - 1->2->3->None --> 3->2->1->None
            - curr is our reversed head
                
        '''

        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        point1 = head
        point2 = slow.next
        slow.next = None

        prev = None
        
        # curr is our head of the reversed list
        while point2:
            temp = point2.next
            point2.next = prev
            
            prev = point2
            point2 = temp

        '''
        point1: 2->4->6->None
        curr: 8->10->None

        temp1 = point1.next -- 4->6->None -- 6->None
        temp2 = curr.next -- 10->None -- None

        point1.next = curr -- 2->10->None -- 4->10->None
        curr.next = temp1 -- 2->10->4->6->None -- 4->10->6->None

        point1 = temp1  -- 4->6->None
        curr = temp2 -- 10->None
        '''
        
        while prev:
            temp1 = point1.next
            temp2 = prev.next

            point1.next = prev
            prev.next = temp1

            point1 = temp1
            prev = temp2
        

