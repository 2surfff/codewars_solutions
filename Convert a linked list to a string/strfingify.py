class Node():
    def __init__(self, data, next = None):
        self.data = data
        self.next = next

def stringify(node: 'Node'):
    result = ''
    while node:
        result += f'{node.data} -> '
        node = node.next
    result += 'None'

    return result
