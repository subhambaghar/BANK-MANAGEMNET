import streamlit as st
from bank import Bank

def main():
    st.set_page_config(page_title="Bank App", page_icon="🏦")
    st.title("🏦 Streamlit Bank Application")
    st.markdown("---")
    
    bank = Bank()
    
    menu = [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "View Account Details",
        "Update Account",
        "Delete Account"
    ]
    
    choice = st.sidebar.selectbox("Menu", menu)
    
    if choice == "Create Account":
        st.subheader("Create New Account")
        
        col1, col2 = st.columns(2)
        with col1:
            first_name = st.text_input("First Name", key="create_first_name")
        with col2:
            last_name = st.text_input("Last Name", key="create_last_name")
        
        age = st.number_input("Age", min_value=1, max_value=120, step=1, key="create_age")
        email = st.text_input("Email", key="create_email")
        phone = st.text_input("Phone Number", key="create_phone")
        pin = st.text_input("Enter a 4-digit PIN", type="password", max_chars=4, key="create_pin")
        
        if st.button("Create Account"):
            try:
                account_info = bank.create_account(
                    first_name, last_name, age, email, phone, pin
                )
                st.success("Account created successfully!")
                st.write("Please save your account details:")
                st.json(account_info)
            except ValueError as e:
                st.error(str(e))
    
    elif choice in ["Deposit Money", "Withdraw Money", "View Account Details", "Update Account", "Delete Account"]:
        st.subheader(choice)
        account_number = st.text_input("Account Number", key=f"{choice}_acc")
        pin = st.text_input("PIN", type="password", max_chars=4, key=f"{choice}_pin")
        
        user = bank.authenticate(account_number, pin)
        
        if not user:
            st.error("Invalid account number or PIN")
            return
        
        if choice == "Deposit Money":
            amount = st.number_input("Amount to Deposit", min_value=0.01, step=0.01, format="%.2f")
            if st.button("Deposit"):
                try:
                    new_balance = bank.deposit(user, amount)
                    st.success(f"Successfully deposited ${amount:.2f}. New Balance: ${new_balance:.2f}")
                except ValueError as e:
                    st.error(str(e))
        
        elif choice == "Withdraw Money":
            amount = st.number_input("Amount to Withdraw", min_value=0.01, step=0.01, format="%.2f")
            if st.button("Withdraw"):
                try:
                    new_balance = bank.withdraw(user, amount)
                    st.success(f"Successfully withdrew ${amount:.2f}. New Balance: ${new_balance:.2f}")
                except ValueError as e:
                    st.error(str(e))
        
        elif choice == "View Account Details":
            st.write("### Your Account Information:")
            for key, value in user.items():
                if key == "Pin":
                    continue
                st.write(f"**{key}:** {value}")
        
        elif choice == "Update Account":
            st.write("### Current Information:")
            for key, value in user.items():
                if key in ["Pin", "Account Number", "Balance"]:
                    continue
                st.write(f"**{key}:** {value}")
            
            st.write("### Enter new details (leave blank to keep current):")
            
            col1, col2 = st.columns(2)
            with col1:
                new_first = st.text_input("First Name", value=user['First Name'], key="update_first")
            with col2:
                new_last = st.text_input("Last Name", value=user['Last Name'], key="update_last")
            
            new_age = st.number_input("Age", min_value=1, max_value=120, 
                                    value=user['Age'], step=1, key="update_age")
            new_email = st.text_input("Email", value=user['Email'], key="update_email")
            new_phone = st.text_input("Phone Number", value=user['Phone Number'], key="update_phone")
            new_pin = st.text_input("New PIN (leave blank to keep current)", 
                                  value="", max_chars=4, type="password", key="update_pin")
            
            if st.button("Update Details"):
                new_data = {
                    "First Name": new_first if new_first else None,
                    "Last Name": new_last if new_last else None,
                    "Age": new_age,
                    "Email": new_email if new_email else None,
                    "Phone Number": new_phone if new_phone else None,
                    "Pin": new_pin if new_pin else None
                }
                
                try:
                    updated_user = bank.update_details(user, new_data)
                    st.success("Account details updated successfully!")
                except ValueError as e:
                    st.error(str(e))
        
        elif choice == "Delete Account":
            st.warning("### WARNING: This action cannot be undone!")
            st.write("All your account information and funds will be permanently deleted.")
            
            confirm = st.text_input("Type 'DELETE' to confirm", key="delete_confirm")
            
            if st.button("Permanently Delete Account"):
                if confirm == "DELETE":
                    bank.delete_account(user)
                    st.success("Account deleted successfully!")
                else:
                    st.error("Confirmation text did not match. Account not deleted.")
    
    st.sidebar.markdown("---")
    st.sidebar.info("Note: All data is stored locally in 'data.json'")

if __name__ == "__main__":
    main()