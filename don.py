class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    
    def info(self):
        print(f"Name: {self.name} | Balance: {self.balance}")

# ---  Database ---
all_accounts = [] 

while True:
    print("\n" + "="*30)
    print("      🏦 BANK MENU 🏦      ")
    print("="*30)
    print("1. create new acount (Add)")
    print("2. see all acounts (View)")
    print("3. Account Delete ? (Remove)")
    print("4. close (Exit)")

    choice = input("\nenter option (1-4): ")

    # --- Option 1: ADD ---
    if choice == "1":
        name = input("Customer  Naam: ")
        
        try:
            bal = int(input("Balance: "))
            new_acc = Account(name, bal) # Object mein dala
            print(f"✅ GODD LUCK! {name} successfully created acount.")
        except ValueError:
            print("❌ Error: Balance numbers allowed olny!")

    # --- Option 2: VIEW ---
    elif choice == "2":
        print("\n--- 📋 All Accounts List ---")
        if len(all_accounts) == 0:
            print("there is no acount now.....")
        else:
            for acc in all_accounts:
                acc.info()

    # --- Option 3: DELETE 
    elif choice == "3":
        del_name = input("enter name you want to delete? Naam: ")
        found = False # (Flag)
        
        for acc in all_accounts:
            if acc.name == del_name:
                all_accounts.remove(acc) # List 
                print(f"🗑️ {del_name} delete successsfully.")
                found = True
                break # 
        
        if found == False:
            print("❌ this man is not in database.")

    # --- Option 4: EXIT ---
    elif choice == "4":
        print("Allah Hafiz! .")
        break # Loop end
    
    else:
        print("❌ wrong button! 1 to 4 .")