class LinkedList:
    
    def __init__(self):
        self.arr = []

    def get(self, index: int) -> int:
        if index >= len(self.arr):
            return -1
        return self.arr[index]

    def insertHead(self, val: int) -> None:
        self.arr = [val] + self.arr

    def insertTail(self, val: int) -> None:
        self.arr += [val]

    def remove(self, index: int) -> bool:
        if index >= len(self.arr):
            return False

        newSize = len(self.arr) - 1
        newEndIndex = len(self.arr) - 2

        if index <= (newEndIndex):
            for i in range(index, newEndIndex + 1):
                self.arr[i] = self.arr[i + 1]

        
        temp = [0] * newSize
        for i in range(newSize):
            temp[i] = self.arr[i]
        self.arr = temp
        return True
        

    def getValues(self) -> List[int]:
        return self.arr
        
