from linked_list import ListNode

def has_cycle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

# Create cycle: 1 -> 2 -> 3 -> 2
node1 = ListNode(1)
node2 = ListNode(2)
node3 = ListNode(3)

node1.next = node2
node2.next = node3
node3.next = node2  # cycle

print(has_cycle(node1))  # True

# Time Complexity: O(n)
# Space Complexity: O(1)