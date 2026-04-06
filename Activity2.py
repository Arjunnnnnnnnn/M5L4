class computer:
    def __init__(self):
        self.__max_price= 1250
    def sell(self):
        print('Max price of computer is : $', self.__max_price)
    def setmaxprice(self,newmax_price):
        self.__max_price=newmax_price


pc=computer()
pc.sell()
pc.__max_price=5000

pc.setmaxprice(5000)
pc.sell() 