# LAB4
# REMINDER: The work in this assignment must be your own original work and must be completed alone.

class Node:   # You are not allowed to modify this class
    def __init__(self, value=None):  
        self.next = None
        self.value = value
    
    def __str__(self):
        return f"Node({self.value})"

    __repr__ = __str__

class Malloc_Library:

    """
    ** This is NOT a comprehensive test sample, test beyond this doctest
        >>> lst = Malloc_Library()
        >>> lst
        <BLANKLINE>
        >>> lst.malloc(5)
        >>> lst
        None -> None -> None -> None -> None
        >>> lst[0] = 23
        >>> lst
        23 -> None -> None -> None -> None
        >>> lst[0]
        23
        >>> lst[1]
        >>> lst.realloc(1)
        >>> lst
        23
        >>> lst.calloc(5)
        >>> lst
        0 -> 0 -> 0 -> 0 -> 0
        >>> lst.calloc(10)
        >>> lst[3] = 5
        >>> lst[8] = 23
        >>> lst
        0 -> 0 -> 0 -> 5 -> 0 -> 0 -> 0 -> 0 -> 23 -> 0
        >>> lst.realloc(5)
        >>> lst
        0 -> 0 -> 0 -> 5 -> 0
        >>> other_lst = Malloc_Library()
        >>> other_lst.realloc(9)
        >>> other_lst[0] = 12
        >>> other_lst[5] = 56
        >>> other_lst[8] = 6925
        >>> other_lst[10] = 78
        Traceback (most recent call last):
            ...
        IndexError
        >>> other_lst.memcpy(2, lst, 0, 5)
        >>> lst
        None -> None -> None -> 56 -> None
        >>> other_lst
        12 -> None -> None -> None -> None -> 56 -> None -> None -> 6925
        >>> temp = lst.head.next.next
        >>> lst.free()
        >>> temp.next is None
        True
    """

    def __init__(self): # You are not allowed to modify the constructor
        self.head = None
    
    def __repr__(self):  # You are not allowed to modify this method
        current = self.head
        out = []
        while current != None:
            out.append(str(current.value))
            current = current.next
        return " -> ".join(out)

    __str__ = __repr__
    
    def __len__(self):
        # --- YOUR CODE STARTS HERE
        current=self.head
        count=0
        while current is not None:
                current=current.next
                count+=1
        return count

    
    def __setitem__(self, pos, value):
        # --- YOUR CODE STARTS HERE
        if pos>=len(self) or pos<0:
            raise IndexError
        current=self.head
        index=0
        while index<pos:
            current=current.next
            index+=1
        current.value=value
        

    def __getitem__(self, pos):
        # --- YOUR CODE STARTS HERE
        if pos>=len(self) or pos<0:
            raise IndexError
        current=self.head
        index=0
        while index < pos and current !=None:
            current=current.next
            index+=1
        return current.value

    

    def malloc(self, size):
        # --- YOUR CODE STARTS HERE
        for i in range(0,size):
            node=Node(None)
            if self.head is None:
                self.head=node
                self.tail=node
            else:
                self.tail.next=node
                self.tail=node


    def calloc(self, size):
        # --- YOUR CODE STARTS HERE
        self.head=None
        for i in range(0,size):
            node=Node(0)
            if self.head is None:
                self.head=node
                self.tail=node
            else:
                self.tail.next=node 
                self.tail=node


    def free(self):
        # --- YOUR CODE STARTS HERE
        current=self.head
        while current is not None:
            prev=current
            next=current.next
            current.next=None
            current=next
        self.head=None
        self.tail=None


    def realloc(self, size):
        # --- YOUR CODE STARTS HERE
        if len(self)==0:
            self.malloc(size)
        if size> len(self):
            for i in range(size,len(self)):
                node=Node(None)
                if self.head is None:
                    self.head=node
                    self.tail=node
                else:
                    self.tail.next=self.head
                    self.tail=node
        if size<len(self):
            for i in range(size,len(self)):
                current=self.head
                while current.next !=self.tail:
                    current=current.next
                current.next=None
                self.tail=current


    def memcpy(self, ptr1_start_idx, pointer_2, ptr2_start_idx, size):
        # --- YOUR CODE STARTS HERE
        if size>len(self):
             size=len(self)
        if self.head is None:
            return None
        if pointer_2.head is None:
            return None
        if ptr1_start_idx>len(self):
            ptr1_start_idx=len(self)
        if ptr2_start_idx>len(pointer_2):
            ptr2_start_idx=len(pointer_2)
        current=self.head
        index1=0
        while index1<ptr1_start_idx:
            current=current.next
            index1+=1
        target=pointer_2.head
        index2=0
        while index2<ptr2_start_idx:
            target=target.next
            index2+=1
        for i in range(0,size):
            if current is not None and target is not None:
                target.value=current.value
                current=current.next
                target=target.next

def run_tests():
    import doctest
    doctest.testmod(verbose=True)
     

if __name__ == "__main__":
     run_tests()