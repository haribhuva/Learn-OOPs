class employee:
    '''This is employee class'''

    def __init__(self) -> None:
        print("Started executing attributes/data")
        self.id = 'T0159'
        self.salary = 10000
        self.depertment = 'AIML'
        print("attributes/data have been initiated")

    def travel(self, place):
        print(f'Employee {self.id} from the {self.depertment} department, is now travelling to {place}')


hari = employee()

#print(hari.__doc__)
#print(hari.id)
#print(hari.salary)
#print(hari.depertment)
hari.travel('Lexumberg')