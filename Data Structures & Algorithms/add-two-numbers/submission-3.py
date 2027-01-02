# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        '''
        - dummy node to hold sum
        '''

        point1 = l1
        point2 = l2

        carry = 0

        dummy = ListNode(-1)
        pointSum = dummy

        while point1 and point2:
            sum1n2nCarry = point1.val + point2.val + carry

            pointSum.next = ListNode(sum1n2nCarry % 10)

            pointSum = pointSum.next
            point1 = point1.next
            point2 = point2.next

            carry = int(sum1n2nCarry // 10)
    
        while point1:
            sum1nCarry = point1.val + carry
            pointSum.next = ListNode(sum1nCarry % 10)

            pointSum = pointSum.next
            point1 = point1.next

            carry = int(sum1nCarry // 10)
        
        while point2:
            sum2nCarry = point2.val + carry
            pointSum.next = ListNode(sum2nCarry % 10)

            pointSum = pointSum.next
            point2 = point2.next

            carry = int(sum2nCarry // 10)
        
        if carry == 1:
            pointSum.next = ListNode(1)
        
        return dummy.next


        

