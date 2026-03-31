import streamlit as st
import pandas as pd


st.title("💰 Personal Budget Tracker")


if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.subheader("Add a New Expense")


date = st.date_input("Date")
item = st.text_input("Expense Item")
amount = st.text_input("Amount Spent (RM)")


if st.button("Add Expense"):
    try:
        amount = float(amount)

        if amount < 0:
            st.error("Amount cannot be negative!")
        else:
            # Save data
            st.session_state.expenses.append({
                "Date": date,
                "Expense Item": item,
                "Amount Spent (RM)": amount
            })
            st.success(f"Expense '{item}' added successfully!")

    except:
        st.error("Please enter a valid number for amount!")

if st.session_state.expenses:
    st.subheader("Expense Summary")

    df = pd.DataFrame(st.session_state.expenses)
    st.table(df)

   
    total = df["Amount Spent (RM)"].sum()
    st.write(f"**Total Expenses: RM {total:.2f}**")