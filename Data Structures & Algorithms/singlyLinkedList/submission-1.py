class LinkedList:
    
    def __init__(self):
        self.arr: list[int] = []
    
    def get(self, index: int) -> int:
        if index < len(self.arr):
            return self.arr[index]
        return -1

    def insertHead(self, val: int) -> None:
        self.arr.insert(0, val)

    def insertTail(self, val: int) -> None:
        self.arr.append(val)

    def remove(self, index: int) -> bool:
        if index < len(self.arr):
            self.arr.pop(index)
            return True
        return False

    def getValues(self) -> List[int]:
        return self.arr
