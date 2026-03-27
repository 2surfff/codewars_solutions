class Node(object):
    def __init__(self, data=None):
        self.data = data
        self.next = None

def loop_size(node):
    current = node.next
    current_next = node.next.next

    while current != current_next:
        current = current.next
        current_next = current_next.next.next

    loop_length = 1
    current_next = current_next.next

    while current != current_next:
        loop_length += 1
        current_next = current_next.next

    return loop_length
