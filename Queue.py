# Enqueue
queue = []
queue.append("M")
queue.append("O")
queue.append("H")
queue.append("O")
queue.append("B")
queue.append("B")
queue.append("O")
queue.append("T")
print("Queue: ",queue)

# Peek
frontElement = queue[0]
print("Peek element: ",frontElement)

# Dequeue
poppedElement=queue.pop(0)
print("Popped element: ",poppedElement)
print("Queue after Dequeue: ",queue)

#isEmpty
isEmpty = not bool(queue)
print("isEmpty: ",isEmpty)

#size
print("Size: ", len (queue))