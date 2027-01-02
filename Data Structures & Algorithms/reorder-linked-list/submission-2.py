# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        if not head:
            return None

        fast = head
        slow = head

        while fast.next and fast.next.next:
            fast = fast.next.next
            slow = slow.next
        
        curr = slow.next
        slow.next = None

        prev = None
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        
        list1 = head
        list2 = prev

        while list2:
            list1_next = list1.next
            list2_next = list2.next

            list1.next = list2
            list2.next = list1_next

            list1 = list1_next
            list2 = list2_next
            
