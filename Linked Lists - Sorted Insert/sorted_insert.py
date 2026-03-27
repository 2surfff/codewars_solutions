""" For your information:
class Node(object):
    def __init__(self, data):
        self.data = data
        self.next = None
"""

class Node(object):
    def __init__(self, data):
        self.data = data
        self.next = None

def sorted_insert(head, data):
    data = Node(data)

    if head is None:
        return data

    if data.data < head.data:
        data.next = head
        return data

    current = head
    while current.next is not None and current.next.data < data.data:
        current = current.next

    old_next = current.next
    current.next = data
    data.next = old_next
    return head
