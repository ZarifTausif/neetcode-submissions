# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head.next:
            return
        beginning=head
        s=head
        f=head.next

        while f.next:
            f=f.next.next if f.next.next else f.next
            s=s.next
            
        #middle is where s.next lands when f is at the end.
        beforemid=s
        s=s.next
        beforemid.next=None
        prev=None
        while s:
            temp=s.next
            s.next=prev
            prev=s
            s=temp
        s=prev
        
        while s:
            temp1=beginning.next
            temp2=s.next
            beginning.next=s
            s.next=temp1
            beginning=temp1
            s=temp2
        
            


            


        