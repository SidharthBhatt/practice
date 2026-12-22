# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        return self.mergeTwoListsHelper(list1, list2, "flag", "flag"); 
            
    def mergeTwoListsHelper(self, list1, list2, helper, head):

        if list1 is None and list2 is None:
            if head is "flag" or head is None:
                return None
            else:
                return head
        elif not list1 is None and list2 is None: 
            if helper == "flag":
                helper = list1
                head = list1
            else:
                helper.next = list1
                helper = helper.next
            return self.mergeTwoListsHelper(list1.next, list2, helper, head)
        elif list1 is None and not list2 is None: 
            if helper == "flag":
                helper = list2
                head = list2
            else:
                helper.next = list2
                helper = helper.next
            return self.mergeTwoListsHelper(list1, list2.next, helper, head)
        elif list1.val < list2.val:
            if helper == "flag":
                helper = list1
                head = list1
            else:
                helper.next = list1
                helper = helper.next
            return self.mergeTwoListsHelper(list1.next, list2, helper, head)
        else:
            if helper == "flag":
                helper = list2
                head = list2
            else:
                helper.next = list2
                helper = helper.next
            return self.mergeTwoListsHelper(list1, list2.next, helper, head)

