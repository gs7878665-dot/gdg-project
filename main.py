import csv


class information:

    def __init__(self):
        self.store = {}      
        self.pay_per_head = 0
        self.will_pay = {}   
        self.will_get = {}   
        self.settled = []    

    def add(self, name, amt_paid):
        self.store[name] = amt_paid

    def total(self, total_people, total_amt):
        self.pay_per_head = total_amt // total_people   

    def calculate(self):
        self.will_pay = {}
        self.will_get = {}
        self.settled = []

        for name, amt in self.store.items():

            if amt > self.pay_per_head:
               
                self.will_get[name] = amt - self.pay_per_head

            elif amt < self.pay_per_head:
                
                self.will_pay[name] = self.pay_per_head - amt

            else:
               
                self.settled.append(name)

      
        print("\t RESULTS")
        print("Per Head Amount:", self.pay_per_head)

        print("\nPeople who MUST PAY:")
        for name, amt in self.will_pay.items():
            print(f"{name} must pay {amt} rupees")
            with open ("Will_pay.csv","a") as f:
                writer=csv.writer(f)
                writer.writerow([name,amt])


        print("\nPeople who WILL GET BACK:")
        for name, amt in self.will_get.items():
            print(f"{name} will get {amt} rupees")
            with open ("will_get.csv","a") as f:
                writer=csv.writer(f)
                writer.writerow([name,amt])
     
        print("\nPeople who are SETTLED:", self.settled)
        if (len(self.settled)!=0):
            with open ("settled.csv","a") as f:
                writer=csv.writer(f)
                writer.writerow(self.settled)


class read:
    def __init__(self):
        a=[]

    def read_payer(self):
        with open("will_pay.csv","r") as r:
            read=csv.reader(r)
            for i in read:
                for j in i:
                    print(j)


    def read_getter(self):
        with open("will_get.csv","r") as r:
            read=csv.reader(r)
            for i in read:
                for j in i:
                    print(j)


    def read_settled(self):
        with open("settled.csv","r") as r:
            read=csv.reader(r)
            for i in read:
                print(i)


  
        
p1=information()
p2=read()



choice=int(input("""\tChhose what u want to see from the following options:
                 1. Add data.
                 2. Print the data of people who have to pay.
                 3. Print the data of the people who will get some pay
                 4. Print the data of people who are settled\n"""))


print("\n\n")
if (choice==1):
    number=int(input("Enter the number of people who went to party : "))
    total=int(input("Enter the total amount paid : "))
    amt_per_person=number/total
    for i in range(0,number):
        name=input(f"Enter the name of {i+1} person: ")
        paid=int(input(f"Enter the amount paid by {i+1} person : "))
        p1.add(name,paid)
    p1.total(number,total)
    p1.calculate()



elif choice==2:
    p2.read_payer()
elif choice == 3: 
    p2.read_getter()
elif choice == 4:
    p2.read_settled()
else:
    print("You entered a wrong input, enter from the options provided, thanks")