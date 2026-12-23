def digit_sum(x):
    s = str(abs(x))
    return sum(int(c) for c in s if c.isdigit())


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def remove(self, data):
        if not self.head:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        current = self.head
        while current.next and current.next.data != data:
            current = current.next
        if current.next:
            current.next = current.next.next

    def sort(self, reverse=False):
        self.head = self._merge_sort(self.head, reverse)

    def _merge_sort(self, head, reverse):
        if not head or not head.next:
            return head
        mid = self._get_middle(head)
        right = mid.next
        mid.next = None
        left = self._merge_sort(head, reverse)
        right = self._merge_sort(right, reverse)
        return self._merge(left, right, reverse)

    def _get_middle(self, head):
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def _merge(self, left, right, reverse):
        dummy = Node(0)
        tail = dummy
        while left and right:
            if (digit_sum(left.data) <= digit_sum(right.data)) != reverse:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next
        tail.next = left or right
        return dummy.next

    def display(self):
        result = []
        current = self.head
        while current:
            result.append(str(current.data))
            current = current.next
        return " -> ".join(result)


if __name__ == "__main__":
    print("Введите числа через пробел:")
    data = list(map(float, input().split()))

    lst = SinglyLinkedList()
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
