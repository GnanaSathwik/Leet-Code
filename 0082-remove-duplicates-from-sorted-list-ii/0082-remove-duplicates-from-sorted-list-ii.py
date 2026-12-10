# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        if not head:
            return head
        
        dummy = ListNode(0)
        dummy.next = head
        r = dummy
        q = head
        p = q.next
        
        while  p :
            if q.val == p.val:
                while p and (p.val == q.val):
                    p = p.next
                    
                r.next = p
                q = r.next
                p = q.next if q else None
                
            else: 
                r = q      
                q = p
                p = q.next
        
        return dummy.next

                

        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        