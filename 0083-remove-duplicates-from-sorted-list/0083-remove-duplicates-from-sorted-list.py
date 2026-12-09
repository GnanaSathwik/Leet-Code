# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        if not head:
            return head
        arr = [head.val]
        p = head
        q = p.next
        
        while q != None:
            if q.val in arr:
                p.next = q.next
                q = p.next
                continue
            else:
                arr.append(q.val)
                p = q
                q = q.next
        
        return head 




        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        