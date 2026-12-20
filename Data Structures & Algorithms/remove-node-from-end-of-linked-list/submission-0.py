# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        length=1
        Npos=0
        r=head

        while r.next:
            r=r.next
            length+=1
        
        Npos=length-n
        pos=0
        prev=None
        l=head
        while pos<=Npos:
            temp=l
            l=l.next
            if pos==Npos:
                if not prev:
                    return l
                else:
                    prev.next=l
                    temp.next=None
                return head
            prev=temp
            pos+=1

        