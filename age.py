import streamlit as st
from datetime import date



st.title("DOB to age Converter")


dob = st.date_input("Enter your date of birth",min_value=date(1900,1,1),max_value=date.today())


st.write("You selected dob->",dob)

today = date.today()


age= today.year - dob.year - ((today.month,today.day) < (dob.month,dob.day))


st.success(f"Your Current age is {age} years")

# '''(today.month, today.day) < (dob.month, dob.day)

# This checks if your birthday has not yet come this year.

# It returns:

# True → if birthday is still ahead (has not occurred yet).

# False → if birthday has already passed.

# In Python:

# True is treated as 1

# False is treated as 0

# Subtract that boolean (0 or 1)

# If your birthday hasn’t come yet this year → subtract 1 from your age.

# If it has already passed → subtract 0.'''