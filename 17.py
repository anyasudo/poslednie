def digit_sum(x):
    s = str(abs(x))
    return sum(int(c) for c in s if c.isdigit())


class CNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = CNode(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return
        current = self.head
        while current.next != self.head:
            current = current.next
        current.next = new_node
        new_node.next = self.head

    def remove(self, data):
        if not self.head:
            return
        if self.head.data == data:
            if self.head.next == self.head:
                self.head = None
                return
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = self.head.next
            self.head = self.head.next
            return
        current = self.head
        while current.next != self.head and current.next.data != data:
            current = current.next
        if current.next != self.head:
            current.next = current.next.next

    def sort(self, reverse=False):
        if not self.head:
            return
        data = []
        current = self.head
        while True:
            data.append(current.data)
            current = current.next
            if current == self.head:
                break
        data.sort(key=digit_sum, reverse=reverse)
        self.head = None
        for item in data:
            self.append(item)

    def display(self):
        if not self.head:
            return ""
        result = []
        current = self.head
        while True:
            result.append(str(current.data))
            current = current.next
            if current == self.head:
                break
        return " -> ".join(result) + f" -> {self.head.data}"


if __name__ == "__main__":
    print("Введите числа через пробел:")
    data = list(map(float, input().split()))

    lst = CircularLinkedList()
    for x in data:
        lst.append(x)

    print("Исходный список:", lst.display())

    lst.sort()
    print("Отсортированный список:", lst.display())

    print("Введите элемент для удаления:")
    try:
        val = float(input())
        lst.remove(val)
        print("После удаления:", lst.display())
    except ValueError:
        print("Некорректный ввод")
