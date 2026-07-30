class ParkingQueue:
    def __init__(self, size):
        self.queue = []
        self.max_size = size

    def enqueue(self, car):
        if len(self.queue) == self.max_size:
            print("Parking Queue is Full")
        else:
            self.queue.append(car)
            print(f"Car '{car}' entered the parking queue")

    def dequeue(self):
        if len(self.queue) == 0:
            print("Parking Queue is Empty")
        else:
            car = self.queue.pop(0)
            print(f"Car '{car}' exited the parking queue")

    def show(self):
        if len(self.queue) == 0:
            print("Parking Queue is Empty")
        else:
            print("Cars currently in queue:", end=" ")
            for car in self.queue:
                print(car, end=" ---> ")
            print("NULL")

 
size = int(input("Enter the maximum queue size: "))
parking = ParkingQueue(size)

while True:
    print("\n--- Car Parking Queue Menu (Array Implementation) ---")
    print("1. Enqueue (Car Entry)")
    print("2. Dequeue (Car Exit)")
    print("3. Show Queue")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        car = input("Enter car number to enqueue: ")
        parking.enqueue(car)

    elif choice == 2:
        parking.dequeue()

    elif choice == 3:
        parking.show()

    elif choice == 4:
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice")
