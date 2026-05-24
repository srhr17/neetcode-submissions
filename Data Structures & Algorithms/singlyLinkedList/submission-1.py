class LinkedList:
    
    def __init__(self):
        self.li = []
    
    def get(self, index: int) -> int:
        if index>=len(self.li):
            return -1
        return self.li[index]

    def insertHead(self, val: int) -> None:
        self.li = [val]+self.li

    def insertTail(self, val: int) -> None:
        self.li.append(val)

    def remove(self, index: int) -> bool:
        if index>=len(self.li):
            return False
        
        self.li.pop(index)


        return True

    def getValues(self) -> List[int]:
        return self.li
