# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        '''
        Understand:
            - addTwoNumbers: [list] [list] -> [list]
            - given two linked lists that represent (+) int, in reversed order, return the sum in reversed order
        '''
        point1 = l1
        point2 = l2

        num1 = ""
        num2 = ""

        while point1:
            num1 += str(point1.val)
            point1 = point1.next
        
        while point2:
            num2 += str(point2.val)
            point2 = point2.next
        
        num1Rev = num1[::-1]

        num2Rev = num2[::-1]

        totalSum = int(num1Rev) + int(num2Rev)

        revSum = str(totalSum)[::-1]

        point2 = None

        for i in range(len(revSum)):
            if i == 0:
                point1 = ListNode(revSum[i])
                point2 = point1
            else:
                point2.next = ListNode(revSum[i])
                point2 = point2.next

        return point1



