# This is hard the idea is: 1. find midpoint 2. reverse the list after the midpoint 3. merge first half with the reversed second half
# However, the code was hard to w
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. find midpoint using fast and slow pointers
        fast = head
        slow = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        mid = slow.next
        # 2. reverse the second half
        slow.next = None # This is important, but why??   
        prev = None
        while mid:
            nxt = mid.next
            mid.next = prev
            prev = mid
            mid = nxt
            print(f"prev = {prev.val}")
        # 3. merge the two halves
        first, second = head, prev

        while second :

            temp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = temp1
            first = temp1
            second = temp2

            





