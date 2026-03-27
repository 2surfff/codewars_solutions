def linked_list_from_string(list_repr: str) -> Node | None:
    parts = list_repr.split(" -> ")
    if parts[0] == "None":
        return None
    head = Node(int(parts[0]))
    current =  head
    for data in parts[1:-1]:
        current.next = Node(int(data))
        current = current.next
    return head
