# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        remainder = 0
        l4 = ListNode("Hello World!")
        curr = l4
        while l1 or l2 or remainder:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            total = v1 + v2 + remainder
            curr.next, remainder = ListNode(total % 10), total // 10
            curr = curr.next
        return l4.next
        
