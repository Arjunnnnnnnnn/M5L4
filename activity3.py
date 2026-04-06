class point:
    def __init__(self,x,y):
        self.x=int(input('Enter a value for X coordinate : '))
        self.y=int(input('Enter a value for Y coordinate : '))
    def give(self):
        print(f'The point is : ({self.x},{self.y})')

obj=point('','')
obj.give()