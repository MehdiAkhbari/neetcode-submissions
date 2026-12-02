# First: find the length of the list, then remove the (len - n)'th element by changing it's previous node's next to the one after it. 
# Edge cases are important: If first node is to removed: head = head.next
# If last node is to removed: the previous node's next should be None.
# Otherwise previous node's next should be the next of its next.

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        list_len = 0
        pointer = head
        while pointer:
            list_len += 1
            if pointer.next != None:
                pointer = pointer.next
            else:
                break
            
        print(list_len)
        print(list_len-n)
        pointer = head
        if list_len - n == 0:
            head = head.next
            return head
        for _ in range(list_len-n - 1):
            pointer = pointer.next
        print(pointer.val)
        if n == 1:
            pointer.next = None
        else:
            pointer.next = pointer.next.next
        
            

        return head

        
