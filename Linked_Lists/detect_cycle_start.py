from linked_list import ListNode

def detect_cycle_start(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None # No cycle
    
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next
    
    return slow.value

# Create cycle: 1 -> 2 -> 3 -> 2
node1 = ListNode(1)
node2 = ListNode(2)
node3 = ListNode(3)

node1.next = node2
node2.next = node3
node3.next = node2  # cycle

print(detect_cycle_start(node1))  
