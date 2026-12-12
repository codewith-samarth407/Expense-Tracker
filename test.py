from turtle import textinput
import pandas as pd
import streamlit as st
from database import add_expense,show_expenses,searchexpenses,delete_expense1,delete_expense,calulateexpense
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.sidebar.title("Expense Tracker")

menu = st.sidebar.radio(
    "Navigation",
    ["Expense Dashboard", "Add Expense", "View Expenses", "Search Expenses","Delete Expense","Total"]
)

st.title(menu)
if menu=="Expense Dashboard":
   
    st.caption("overview  of your dashboard")
    expenses = show_expenses()
    total = calulateexpense()
    count = len(expenses)
    average = total / count if count > 0 else 0
    col1, col2, col3 = st.columns(3)
        
    col1.metric("Total Spending", f"{total:,.2f}")
    col2.metric("Total Transactions", count)
    col3.metric("Average Expense", f"{average:,.2f}")
    st.divider()
    df = pd.DataFrame(
    expenses,
    columns=["id", "name", "amount"]
    )
    st.bar_chart( 
    df,
    x="name",
    y="amount"
) 
    st.divider()
    
    st.subheader("Recent Transactions")

    recent = df.tail(5)

    st.dataframe( 
    recent,
    hide_index=True,
    use_container_width=True
)
     
if menu=="Add Expense":
    st.subheader("FILL DATA")
    with st.form("expense_form"):
        name=st.text_input("enter expense name")
        amount=st.number_input("enter amount ",
            min_value=0.01,
            step=1.0)
        submitted=st.form_submit_button("submit");
    if submitted:
         add_expense(name,amount)
         st.success("Expense added successfully!")
    else:
        st.error("Please enter an expense name")


elif menu=="View Expenses":
    st.subheader("List of Expenses")
    expenses=show_expenses()
    if expenses:
        st.dataframe(
            expenses,
            column_config={
                0:"id",
                1:"name",
                2:"amount" 
            }
        )
        
elif menu=="Search Expenses":
    st.subheader("Enter name  to search ")
    name=st.text_input("enter")
    data=searchexpenses(name)
    if data:
        st.dataframe(
            data,
             column_config={
                0:"id",
                1:"name",
                2:"amount"
            }
        )
    else:
        st.error("not Found")    
elif menu=="Delete Expense":
    st.subheader("Delete records")
    id=st.number_input("enter id to delete records")
    n=delete_expense1(id)
    if(n>0):
        st.success(f"{n} Records Deleted")

    else:
        st.error(" NO Records found to Delete")
    st.subheader("Delete ALL")
    d=st.button("Delete ALL ")
    if d:
        dn=delete_expense()
        if dn>0:
            st.success(f"{dn} values are deleted ")
        else:
            st.error("NO values to delete");
elif menu=="Total":
    data =calulateexpense()
    if data:
        st.info(data)
    else:
        st.write("0");


    



    
        
