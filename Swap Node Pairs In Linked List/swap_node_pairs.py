class Node:
    def __init__(self, next=None):
        self.next = next

def swap_pairs(head):
    if head is None or head.next is None:
        return head
    new_head = head.next
    prev = None
    current = head
    while current is not None and current.next is not None:
        old_current = current
        new_current = current.next.next
        current = current.next
        current.next = old_current
        old_current.next = new_current

        if prev is not None:
            prev.next = current

        prev = old_current
        current = new_current
    return new_head
