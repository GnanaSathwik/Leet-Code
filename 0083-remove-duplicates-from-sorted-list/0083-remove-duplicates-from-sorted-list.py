# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        if not head:
            return head
        
        p = head
        q = p.next
        
        while q != None:
            if q.val == p.val:
                p.next = q.next
                q = p.next
            else:
                p = q
                q = p.next
            
        
        return head 




        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        