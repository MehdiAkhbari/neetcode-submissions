# Just need to calculate sum and carry, create nodes, update their values, and go to the next digit. Don't forget the last digit.
# This is my code which is not super beautiful. More good looking code in solutions.
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        
        new_node = ListNode()
        res = ListNode(next = new_node)
        c = 0
        prev_node = res
        while l1 and l2:
            
            s = (l1.val + l2.val + c) % 10            
            c = (l1.val + l2.val + c) // 10 
            new_node = ListNode(val = s)
            prev_node.next = new_node
            prev_node = new_node
            l1 = l1.next
            l2 = l2.next

        while l1:
            s = (l1.val + c) % 10            
            c = (l1.val + c) // 10 
            new_node = ListNode(val = s)
            prev_node.next = new_node
            prev_node = new_node
            l1 = l1.next
            # l2 = l2.next

        while l2:
            s = (l2.val + c) % 10            
            c = (l2.val + c) // 10 
            new_node = ListNode(val = s)
            prev_node.next = new_node
            prev_node = new_node
            l2 = l2.next    

        if c:
           new_node = ListNode(val = c)
           prev_node.next = new_node

        return res.next

        
