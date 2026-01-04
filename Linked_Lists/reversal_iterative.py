from linked_list import ListNode
import traversal

def reversal(head):
    prev = None
    current = head
    while current:
        next_node = current.next    # save next
        current.next = prev         # reverse pointer
        prev = current              # move prev
        current = next_node         # move current
    return prev # return new head

head = ListNode(5, ListNode(6, ListNode(10)))
traversal.tranverse(reversal(head))

# Time Complexity: O(n)
# Space Complexity: O(1)
