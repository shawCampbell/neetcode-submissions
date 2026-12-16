# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = prev = ListNode(0)
        while list1 or list2:
            val1, val2 = list1.val if list1 else float('inf'), list2.val if list2 else float('inf')

            if val1 <= val2:
                nxt = list1
                list1 = list1.next
            else:
                nxt = list2
                list2 = list2.next
            
            prev.next = nxt
            prev = nxt
        
        return dummy.next
