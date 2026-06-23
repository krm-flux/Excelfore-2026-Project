class Node:
    def __init__(self,data):
        self.data = data
        self.next= None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next=new_node

    def display(self):
        last =  self.head
        while last:
            print(last.data, end=" -> ")
            last = last.next
        print("end")

ll_cars= LinkedList()
ll_cars.append("Alfa Romeo")
ll_cars.append("Ferrari")
ll_cars.append("Lamborghini")
ll_cars.append("Pagani")
ll_cars.append("Hennessey")

ll_cars.display()