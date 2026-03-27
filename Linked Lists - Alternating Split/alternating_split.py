class Node(object):
    def __init__(self, data=None):
        self.data = data
        self.next = None

class Context(object):
    def __init__(self, first, second):
        self.first = first
        self.second = second

def alternating_split(head):
    current = head
    first = current
    second = current.next
    current = current.next.next

    first_content = first
    second_content = second

    while current is not None:
        first.next = current
        first = first.next
        if second is not None:
            second.next = current.next
            second = second.next

        if current.next:
            current = current.next.next
        else:
            current = None


    first.next = None
    if second is not None:
        second.next = None

    return Context(first_content, second_content)
