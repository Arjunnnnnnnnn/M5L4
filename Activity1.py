class yes:
    __privateVar=123456
   
    def __privMeth(self):
        print('Hello guys.')
    def hello(self):
        print('The variable is :', yes.__privateVar)
    
    
math=yes()
math.hello()
math.__privMeth()


