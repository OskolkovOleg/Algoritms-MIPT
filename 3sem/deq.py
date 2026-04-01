
class Deque():
    def __init__(self, n):
        self.arr = [0]*n
        self.cap = n
        self.front = 0 # Надо на [)
        self.back = 0
        self.num_elem = 0
    
    def cap_up(self):
        self.arr_tmp = [0]*self.cap*2
        self.back = 0
        for i in range(self.cap):
            self.arr_tmp[i] = self.arr[(self.front+i)%self.cap]
            self.back+=1
        self.front = 0
        self.arr=self.arr_tmp
        self.cap*=2
        
        
        
    def push_back(self, v):
        if self.front == self.back and self.num_elem>1:
            self.cap_up()
        
        self.arr[self.back] = v
        self.back = (self.back+1)%self.cap
        self.num_elem += 1
        
    def push_front(self, v):
        if self.front == self.back and self.num_elem>1:
            self.cap_up()
  
        
        self.front = (self.front-1)%self.cap
        self.arr[self.front] = v
        self.num_elem += 1
        
    def pop_back(self):
        self.arr[self.back-1] = 0
        self.back = (self.back-1)%self.cap
        self.num_elem -= 1
        
    def pop_front(self):
        self.arr[self.front] = 0
        self.front = (self.front+1)%self.cap
        self.num_elem -= 1
    
    def at(self, i):
        return self.arr[(self.front+i)%self.cap]
    
a = Deque(4)
# a.push_back(1)
# print(a.arr)
# print(a.front, a.back)
# a.push_front(-1)
# print(a.arr)
# print(a.front, a.back)
# a.push_back(2)
# print(a.arr)
# print(a.front, a.back)
# a.push_front(-2)

# print(a.arr)
# print(a.front, a.back)
# a.push_back(3)
# print(a.arr)
# a.pop_back()
# print(a.arr)
# a.pop_front()
# print(a.arr)
for i in range(1,30,1):
    if i%2==0:
        a.push_back(i)
    else:
        a.push_front(i)
    print(a.arr)