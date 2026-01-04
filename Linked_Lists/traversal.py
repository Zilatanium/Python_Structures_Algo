from linked_list import ListNode
def tranverse(head):
    current = head
    while current:
        print(current.value, end="->")
        current = current.next
    print("None")

head = ListNode(5, ListNode(6, ListNode(10)))
tranverse(head)

# Time Complexity: O(n)
# Space Complexity: O(1)
