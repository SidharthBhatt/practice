# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head is None:
            return head
        prev_x = head
        x = head.next

        while x is not None:
            if x.val == prev_x.val and not x.next is None:
                prev_x.next = x.next
            elif x.val == prev_x.val:
                prev_x.next = None
            else:
                prev_x = x
            x = x.next

        return head 
            



        