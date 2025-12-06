🥳 Party Expense Splitter

This is a simple Python CLI project I built to solve a very real and very common problem:
Who owes how much after a party? 😭

Instead of arguing, guessing, or manually calculating, this tool lets you enter how much each friend paid and instantly tells you:

Their fair share

Who still has to pay

Who gets money back

Who is already settled

All results are saved neatly into CSV files so you can check them anytime.

🧠 Why This Project Exists

If you've ever gone out with friends, you know exactly what happens at the end:

“Bro, I paid 1000, you paid 200, Amit paid nothing… so who owes what?”

And then 30 minutes of chaos.

So I decided to automate it.

This program:

Takes each person’s actual payment

Calculates the fair per-head amount

Tells exactly who owes and who gets money

Stores everything in CSV files

Lets you view these files later from the menu

Everything is built using simple OOP concepts and Python's built-in csv module.

🗂️ Folder Structure
gdg-project/
├── main.py          # The main program logic
├── Will_pay.csv     # Auto-generated: people who still need to pay
├── will_get.csv     # Auto-generated: people who should receive money
├── settled.csv      # Auto-generated: people who are already settled
└── README.md        # This file :)


✔️ CSV files are created automatically after running option 1.

📌 Classes Used
📘 class information

This is where all the main logic lives.

Stores:

store: {name: amount_paid}

pay_per_head: the fair share for each person

will_pay: {name: amount_owed}

will_get: {name: amount_to_receive}

settled: [names] who already paid exactly their part

Does:

add(name, amt_paid) → adds a person’s payment

total(total_people, total_amt) → figures out the per-head amount

calculate() → decides who must pay, who gets money, and who is settled + writes CSV outputs

📗 class read

This class simply reads the CSV outputs and prints them nicely.

read_payer() → shows Will_pay.csv

read_getter() → shows will_get.csv

read_settled() → shows settled.csv

Nothing fancy, but useful for checking data without recalculating.

🚀 How the Program Flows

Run main.py

You get a menu:

1. Add data and calculate who pays/gets  
2. View list of people who must pay  
3. View list of people who will get money back  
4. View list of settled people  


If you choose option 1:

Enter total number of people

Enter the total bill

Enter each person’s name + amount they paid

Program calculates everything

Shows results

Saves to CSV files

Options 2, 3, and 4 simply display the data from previously generated CSV files.

▶️ How to Run the Project
Requirements

Python 3 installed

Running the script

Just open terminal and run:

python main.py


Follow the menu and you're good to go.

🧪 Sample Input & Output
Input:
Choose what you want to do:
1. Add data and calculate who pays/gets.
2. Print the data of people who have to pay.
3. Print the data of the people who will get some pay.
4. Print the data of people who are settled
1

Enter the number of people who went to party : 4
Enter the total amount paid : 1600
Enter the name of 1 person: Gaurav
Enter the amount paid by Gaurav: 1000
Enter the name of 2 person: Rahul
Enter the amount paid by Rahul: 200
Enter the name of 3 person: Amit
Enter the amount paid by Amit: 0
Enter the name of 4 person: Neha
Enter the amount paid by Neha: 400

Output:
     RESULTS
Per Head Amount: 400

People who MUST PAY:
Rahul must pay 200 rupees
Amit must pay 400 rupees

People who WILL GET BACK:
Gaurav will get 600 rupees

People who are SETTLED: ['Neha']

CSV Files Generated:

Will_pay.csv

Rahul,200
Amit,400


will_get.csv

Gaurav,600


settled.csv

Neha
