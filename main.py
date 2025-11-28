name=[]
payer=[]
paid=[]
n=int(input("Please enter the number of people who were in the party : "))
for i in range(0,n):
    n=input("Kindly Enter your name : ").lower()
    name.append(n)

amount=int(input("Enter the total amount paid : "))
involved=int(input("Enter the number of people involved in the split of bill : "))
amt_paid_per_person=amount//n


for j in range (0,involved):
    a=input("Enter the name of the payer : ").lower()
    payer.append(a)


for k in range(0,involved):
    name=payer[k]
    q=int(input(f"Enter the amount paid by {name} : "))
    paid.append(q)

for l in range (0,len(paid)):
    print(payer[l], "paid ",paid[l])

#print(name)
#print(payer)
