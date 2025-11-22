# Project 3 - Online Order System Simulation
# Author: Matthew Fortune

from collections import deque

# -----------------------------
# ORDER CLASS
# -----------------------------
# This represents a single order made by a customer.
# It stores the order number, customer name, and product.
class Order:
    def __init__(self, order_number: int, customer_name: str, product_name: str):
        self.order_number = order_number
        self.customer_name = customer_name
        self.product_name = product_name


    def __str__(self):
        return f"Order #{self.order_number} - {self.customer_name} - {self.product_name}"


# -----------------------------
# NODE CLASS FOR LINKED LIST
# -----------------------------
# Each node will store an Order and a reference to the next node.
class Node:
    def __init__(self, order: Order):
        self.order = order
        self.next = None


# -----------------------------
# SINGLY LINKED LIST
# -----------------------------
# Stores ALL orders ever created (even if undone).
# Only one record per unique order.
class OrderHistoryList:
    def __init__(self):
        self.head = None

    # Insert a new order at the END of the list
    def insert(self, order: Order):
        new_node = Node(order)

        # If the list is empty, make this the head
        if self.head is None:
            self.head = new_node
            return

        # Otherwise, traverse to the end
        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    # Display all orders ever done
    def display(self):
        if self.head is None:
            print("No orders in history yet.")
            return

        current = self.head
        while current:
            print(current.order)
            current = current.next

    # Recursive function to count nodes
    def count_recursive(self, node):
        # Base case: reached end
        if node is None:
            return 0
        # Recursive case: count this node + rest
        return 1 + self.count_recursive(node.next)


# -----------------------------
# GLOBAL DATA STRUCTURES
# -----------------------------
order_queue = deque()      # FIFO queue for pending orders
completed_stack = []       # Stack for fulfilled orders (LIFO)
history = OrderHistoryList()  # Linked list of ALL orders ever made

next_order_number = 1      # Automatically increments for each new order


# -----------------------------
# FUNCTION: ADD NEW ORDER
# -----------------------------
def new_order():
    global next_order_number

    print("\n--- Add New Order ---")
    customer = input("Enter customer name: ")
    product = input("Enter product name: ")

    order = Order(next_order_number, customer, product)
    next_order_number += 1

    # Add to queue
    order_queue.append(order)

    # Add to linked list history ONCE
    history.insert(order)

    print(f"Added to queue: {order}")


# -----------------------------
# FUNCTION: COMPLETE NEXT ORDER
# -----------------------------
def complete_order():
    if not order_queue:
        print("\nNo orders to complete.")
        return

    # Remove next order from queue (FIFO)
    order = order_queue.popleft()

    # Push to stack (completed history)
    completed_stack.append(order)

    print(f"\nCompleted: {order}")


# -----------------------------
# FUNCTION: UNDO LAST ORDER
# -----------------------------
def undo_order():
    if not completed_stack:
        print("\n⚠️ No completed orders to undo.")
        return

    # Pop most recent completed order (LIFO)
    order = completed_stack.pop()

    # Re-add to front of queue
    order_queue.appendleft(order)

    print(f"\n↩️ Order undone and returned to queue: {order}")


# -----------------------------
# FUNCTION: DISPLAY CURRENT QUEUE
# -----------------------------
def display_queue():
    print("\n--- Current Orders in Queue ---")

    if not order_queue:
        print("Queue is empty.")
        return

    for order in order_queue:
        print(order)


# -----------------------------
# FUNCTION: DISPLAY ALL COMPLETED ORDERS
# -----------------------------
def display_completed():
    print("\n--- Completed Orders (Stack History) ---")

    if not completed_stack:
        print("No completed orders yet.")
        return

    # Display from top to bottom
    for order in reversed(completed_stack):
        print(order)


# -----------------------------
# FUNCTION: COUNT TOTAL ORDERS EVER
# -----------------------------
def count_all_orders():
    total = history.count_recursive(history.head)
    print(f"\n Total orders ever made: {total}")


# -----------------------------
# MAIN MENU LOOP
# -----------------------------
def main():
    while True:
        print("\n====== MAIN MENU ======")
        print("1. Add a new order to the queue")
        print("2. Complete the next order")
        print("3. Undo the last completed order")
        print("4. Display current order queue")
        print("5. Display all orders ever done")
        print("6. Count total orders ever (recursive)")
        print("7. Exit")

        choice = input("Select an option (1-7): ")

        # Validate user input
        if not choice.isdigit() or not (1 <= int(choice) <= 7):
            print("\nInvalid choice. Please enter a number 1-7.")
            continue

        choice = int(choice)

        if choice == 1:
            new_order()
        elif choice == 2:
            complete_order()
        elif choice == 3:
            undo_order()
        elif choice == 4:
            display_queue()
        elif choice == 5:
            history.display()
        elif choice == 6:
            count_all_orders()
        elif choice == 7:
            print("\nExiting program. Goodbye!")
            break


# Run the program
if __name__ == "__main__":
    main()
