def singleton(arg):
    l=[]
    def inner():
        if len(l)==0:
            ob=arg()
            l.append(ob)
        return l[0]
    return inner
@singleton
class movie1():
    def __init__(self):
        self.maxtic=150
    def bookings(self):
        print(f'Available tickets are:{self.maxtic}')
        count=int(input("enter the no. of ticket:"))
        if 0<count<=self.maxtic:
            self.maxtic-=count
            print("booked successfully")
        else:
            print("invalid booking")
def bms():
    obj1=movie1()
    obj1.bookings()
user1=bms()
user2=bms()
user3=bms()
        
        