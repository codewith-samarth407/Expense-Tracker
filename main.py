import re
import json
from database import (
    add_expense,
    show_expenses,
    delete_expense,
    calulateexpense,
    searchexpenses
)









def add_expenses():
    name=input("Enter expense name ")
    try:
        amount=int(input("enter your expenses"))
    except ValueError:
        print("expense should be in integer")
    
    if amount<0:
        print("expense cannot be negative ")
        return 0;
    
    print(add_expense(name,amount));


    


def show_expenses1():
    print(show_expenses())

def calculate():
     print(calulateexpense())

   
def clearlist():
    delete_expense()
    print("list cleared");


def searchlist():
     n=input("enter name to be search")

     print(searchexpenses(n))


     calulateexpense()

while True:
    print("\n1. Show expenses")
    print("2. Add expenses")
    print("3. calculate expenses")
    print("4. Exit")
    print("5.clear")
    print("6searchlist")
    

    choice = input("Enter your choice: ")

    print("You selected:", choice)

    if choice == "1":
      
       show_expenses1()

    elif choice == "2":
        add_expenses() 
       

    elif choice == "3":
            calculate() 
    elif choice == "5":
           clearlist()
    elif choice == "6":
              searchlist()
   

    elif choice == "4":
        print("Program exited!")
        break

    else:
        print("Invalid choice!")
