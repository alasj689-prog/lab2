from collections import deque

customers = ["C1", "C2", "C3", "C4", "C5", "C6"]
actions = ["type A", "type B", "bold", "type C", "delete"]
orders = ["coffee", "tea", "coffee", "bread", "coffee", "tea"]
log = ["U3", "U1", "U3", "U2", "U1", "U4"]

# 1. Queue (FIFO) using deque
queue = deque(customers)
served = [queue.popleft() for _ in range(3)]
print("Queue served:", served)
print("Queue waiting:", list(queue))

# 2. Stack (LIFO) using list
stack = []
for action in actions:
    stack.append(action)
undone = [stack.pop() for _ in range(3)]
print("Stack undone:", undone)
print("Stack remaining:", stack)

# 3. Dictionary for order counts
order_counts = {}
for item in orders:
    order_counts[item] = order_counts.get(item, 0) + 1
print("Order counts:", order_counts)

# 4. Set for unique visitors
unique_visitors = sorted(set(log))
print("Unique visitors count:", len(unique_visitors))
print("Unique visitors (sorted):", unique_visitors)