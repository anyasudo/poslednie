def digit_sum(x):
    s = str(abs(x))
    return sum(int(c) for c in s if c.isdigit())


class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        new_node = DNode(data)
        if not self.head:
            self.head = self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def prepend(self, data):
        new_node = DNode(data)
        if not self.head:
            self.head = self.tail = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def remove(self, data):
        current = self.head
        while current and current.data != data:
            current = current.next
        if not current:
            return
        if current.prev:
            current.prev.next = current.next
        else:
            self.head = current.next
        if current.next:
            current.next.prev = current.prev
        else:
            self.tail = current.prev

    def sort(self, reverse=False):
        if not self.head:
            return
        current = self.head.next
        while current:
            key = current.data
            key_sum = digit_sum(key)
            prev = current.prev
            while prev and (digit_sum(prev.data) > key_sum) != reverse:
                prev.next.data = prev.data
                prev = prev.prev
            if prev:
                prev.next.data = key
            else:
                self.head.data = key
            current = current.next

    def display(self):
        result = []
        current = self.head
        while current:
            result.append(str(current.data))
            current = current.next
        return " <-> ".join(result)

    def display_reverse(self):
        result = []
        current = self.tail
        while current:
            result.append(str(current.data))
            current = current.prev
        return " <-> ".join(result)


if __name__ == "__main__":
    print("Введите числа через пробел:")
    data = list(map(float, input().split()))

    lst = DoublyLinkedList()
    for x in data:
        lst.append(x)

    print("Исходный список:", lst.display())
    print("Обратный порядок:", lst.display_reverse())

    lst.sort()
    print("Отсортированный список:", lst.display())

    print("Введите элемент для удаления:")
    try:
        val = float(input())
        lst.remove(val)
        print("После удаления:", lst.display())
    except ValueError:
        print("Некорректный ввод")
