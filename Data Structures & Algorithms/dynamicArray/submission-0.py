class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.length = 0
        self.array = [0] * self.capacity

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
        if self.capacity == self.length:
            self.resize()
        self.array[self.length] = n
        self.length += 1

    def popback(self) -> int:
        self.length -= 1
        return self.array[self.length]

    def resize(self) -> None:
        temp = [0] * (self.capacity * 2)
        for i in range(self.capacity):
            temp[i] = self.array[i]
        self.capacity *= 2
        self.array = temp 

    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity
