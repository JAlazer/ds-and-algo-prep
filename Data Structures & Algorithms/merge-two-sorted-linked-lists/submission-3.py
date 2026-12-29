# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode(-1, None) #dummy
        resPoint = res

        point1 = list1
        point2 = list2

        while point1 and point2:
            if point1.val <= point2.val:
                resPoint.next = point1

                point1 = point1.next
            else:
                resPoint.next = point2

                point2 = point2.next
            resPoint = resPoint.next
        
        while point1:
            resPoint.next = point1
            resPoint = resPoint.next
            point1 = point1.next
        
        while point2:
            resPoint.next = point2
            resPoint = resPoint.next
            point2 = point2.next
        
        return res.next

            

