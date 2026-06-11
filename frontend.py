import streamlit as st
import pandas as pd

# app logo will go here!
st.title("📊 ExpenseLens")
# add style and themes

# st.markdown("""
# ### Welcome to ExpenseLens

# ExpenseLens helps you organize and manage your expenses by extracting information from receipt images.
# Upload a receipt, review the extracted information, make any necessary edits, and save it for future reference.
# """)

# # instructions and descriptions
# with st.expander("How It Works"):
#     st.write("""
#     1. Upload a receipt image.
#     2. ExpenseLens extracts receipt information.
#     3. Review and edit extracted data.
#     4. Save the receipt to your expense database.
#     """)

# with st.expander("Supported Information"):
#     st.write("""
#     - Store name
#     - Date
#     - Total amount
#     - Individual items (when available)
#     - Expense category
#     """)

# # user can upload a file
# uploaded_file = st.file_uploader(
#     "Upload a receipt image",
#     type=["png", "jpg", "jpeg"],
#     help="Upload a clear image of a receipt for automatic information extraction."
# )



# if uploaded_file:
#   st.success("Receipt uploaded successfully!")
#   st.image(uploaded_file, caption="Uploaded Receipt", width=300)

# # add page here
# if st.button("View All Receipts"):
#     st.switch_page(" ")


# # feedback
# st.divider()

# st.subheader("Feedback")

# with st.form("feedback_form"):
#     feedback = st.text_area(
#         "Tell us about your experience using ExpenseLens"
#     )

#     submitted = st.form_submit_button("Submit Feedback")

#     # must save feedback somewhere
#     if submitted:
#         st.success("Thank you for your feedback!")

# st.title("Receipt Details")

# st.write("This is the detailed view page.")


# st.title("Receipt Details")

# st.write("This is the detailed view page.")
from datetime import date
import time

st.subheader("Receipt Summary")

def extract_data(): # will refine 
    return [("2026-06-12", "Pick 'n Pay", 1000, False),
    ("2026-06-02", "Clicks", 550.5, False),
    ("2026-06-22", "Corner Cafe", 250.80, True) ]

def currency():
    return "$"

rows = extract_data()
curr = currency()

with st.form("search_store_form"):
    search_store= st.text_input("Search for receipts from a specific store",
        placeholder=f"e.g. {extract_data()[0][1]}")
    btn_search_stores = st.form_submit_button("Search")  # in readme: add that if category is not a lot and might be connected to other category then might not refelect change in table
    if btn_search_stores:
        # search for results
        results = [receipt for receipt in extract_data() if receipt[1] == search_store]
        if len(results)>0: # if scraping with tag returned results add user category to categories they can filter by
            # st.success("Searching for stores...")
            # time.sleep(4) # so user can see success message before page reloads
            st.
            st.session_state.df = pd.DataFrame(results, columns=["Date", "Store", "Total Cost", "Updated"])
            # st.rerun()
        else:
            st.error(f"Sorry no stores called {search_store} - please search for another store")
        
st.session_state.df = pd.DataFrame(rows, columns=["Date", "Store", "Total Cost", "Updated"])
st.session_state.df.index =  range(1, len(st.session_state.df)+1)

st.write(f"Receipts from {date.today().strftime("%B")}")
st.dataframe(st.session_state.df, column_config ={"Total Cost": st.column_config.NumberColumn("Total Cost", format = f"{curr}%.2f")})

