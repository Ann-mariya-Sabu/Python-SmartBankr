import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import re

# ---------------- GLOBALS ----------------
registered_credentials = None
accounts = {
    "1001": {"name": "Alice Johnson", "balance": 2500.75, "type": "Savings"},
    "1002": {"name": "Bob Smith", "balance": 5120.00, "type": "Checking"},
    "1003": {"name": "Charlie Brown", "balance": 120.50, "type": "Savings"},
}


# ============================================================
# ===================  VALIDATION & LABS  ====================
# ============================================================
def validate_and_submit(entries, net_banking_var, lab_type="lab2"):
    """
    entries: dict of tk.Entry
    net_banking_var: tk.StringVar
    lab_type: 'lab2' | 'lab3' | 'lab4' | 'lab5'
    """
    try:
        name = entries["name"].get().strip()
        if not name:
            raise ValueError("Name cannot be empty.")

        age = int(entries["age"].get())
        if not (18 <= age <= 100):
            raise ValueError("Age must be between 18 and 100.")

        account_type = entries["type"].get().strip()
        if not account_type:
            raise ValueError("Account type cannot be empty.")

        acc_no = int(entries["acc_no"].get())
        if not (10000000 <= acc_no <= 9999999999):
            raise ValueError("Account number must be between 8-10 digits.")

        balance = float(entries["balance"].get())
        if balance < 0:
            raise ValueError("Balance cannot be negative.")

        tx_input = entries["tx"].get().strip().split(",")
        transactions = []
        for t in tx_input:
            t = t.strip().replace("₹", "")
            if t:
                try:
                    transactions.append(float(t))
                except:
                    continue
        if not transactions:
            raise ValueError("At least one valid transaction required.")

        net_banking = net_banking_var.get()

        # ---- LAB3 LIST OPERATIONS ----
        if lab_type in ["lab3", "lab4", "lab5"]:
            original_transactions = transactions.copy()
            first_tx = transactions[0]
            last_tx = transactions[-1]
            last_two_txs = transactions[-2:] if len(transactions) >= 2 else transactions[:]
            transactions.append(-15.0)  # service fee
            transactions.sort()
            transactions.reverse()
            sorted_desc_transactions = transactions.copy()
            transactions.remove(-15.0)

        # ---- LAB4 TUPLE OPERATIONS ----
        if lab_type == "lab4":
            account_info = (name, age, account_type.capitalize(), acc_no, balance, net_banking)
            first_item = account_info[0]
            second_item = account_info[1]
            slice_str = ", ".join(str(i) for i in account_info[:3])
            full_info = account_info + ("India", "SmartBankr")
            name_repeated = (account_info[0],) * 3
            is_savings = "Savings" in account_info
            is_netbanking = "yes" in account_info
            dummy_account = ("Amit", 30, "Current", 12345678, 5000.0, "no")
            is_same_account = account_info == dummy_account

        # ---- LAB5 SET OPERATIONS ----
        if lab_type == "lab5":
            unique_transactions = list(set(transactions))

        # ========== Dashboard Display ==========
        dashboard = f"""
----- Banking Dashboard Summary -----

Account Holder   : {name}
Age              : {age}
Account Type     : {account_type.capitalize()}
Account Number   : {acc_no}
Current Balance  : ₹{balance:.2f}
"""
        if lab_type == "lab2":
            dashboard += "\nRecent Transactions:\n" + "\n".join([f"  - ₹{t}" for t in transactions])

        if lab_type in ["lab3", "lab4", "lab5"]:
            orig_tx_str = ", ".join([f"₹{t}" for t in original_transactions])
            last_two_str = ", ".join([f"₹{t}" for t in last_two_txs])
            sorted_desc_str = ", ".join([f"₹{t}" for t in sorted_desc_transactions])
            dashboard += f"""
--- Transactions List Concepts Demo ---

Original Transactions: {orig_tx_str}

List Indexing:
  First transaction: ₹{first_tx}
  Last transaction: ₹{last_tx}

List Slicing:
  Last two transactions: {last_two_str}

List Methods (after appending -15 service fee, sorting ascending, reversing):
  Transactions sorted descending: {sorted_desc_str}
"""

        if lab_type == "lab4":
            dashboard += f"""
--- Tuple Operations Demo ---
First Item      : {first_item}
Second Item     : {second_item}
First 3 fields  : {slice_str}
With Extra Info : {full_info}
Name x3         : {name_repeated}
Is 'Savings'?   : {'✅ Yes' if is_savings else '❌ No'}
Net Banking?    : {'✅ Yes' if is_netbanking else '❌ No'}
Same as Dummy?  : {'✅ Yes' if is_same_account else '❌ No'}
"""

        if lab_type == "lab5":
            unique_tx_str = ", ".join([f"₹{t}" for t in unique_transactions])
            dashboard += f"""
--- Set Operations Demo ---
Unique Transactions: {unique_tx_str}
"""

        dashboard += f"""
Net Banking Active? : {'✅ Yes' if net_banking == 'yes' else '❌ No'}
-------------------------------------
"""
        messagebox.showinfo("Banking Dashboard", dashboard)

    except ValueError as ve:
        messagebox.showerror("Input Error", str(ve))


# ============================================================
# ===================== ACCOUNT MANAGER ======================
# ============================================================
def build_account_manager(parent):
    """
    Returns a frame with:
      - Search by account number
      - Result label (hidden until success)
      - Add account form
    """
    wrap = ttk.Frame(parent, padding=(10, 10, 10, 10))

    title = ttk.Label(wrap, text="Account Manager", style="SectionTitle.TLabel")
    title.pack(anchor="w", pady=(0, 8))

    # Search section
    search_card = ttk.Frame(wrap, style="Card.TFrame", padding=12)
    search_card.pack(fill="x", pady=(0, 10))

    s_row = ttk.Frame(search_card, style="Card.TFrame")
    s_row.pack(fill="x")
    ttk.Label(s_row, text="Account Number:", style="Label.TLabel").pack(side="left")
    entry_acc = ttk.Entry(s_row, width=24)
    entry_acc.pack(side="left", padx=8)

    # Result label (hidden until successful search)
    result_label = ttk.Label(search_card, text="", style="Result.TLabel", wraplength=480)

    def display_account():
        acc_no = entry_acc.get().strip()
        if acc_no in accounts:
            cust = accounts[acc_no]
            result_label.config(
                text=f"Account No: {acc_no}\nName: {cust['name']}\nBalance: ₹{cust['balance']:.2f}\nType: {cust['type']}"
            )
            # Show only when we have content
            if not result_label.winfo_ismapped():
                result_label.pack(anchor="w", pady=(8, 0))
        else:
            messagebox.showerror("Error", "Account not found!")

    ttk.Button(s_row, text="Search", style="Primary.TButton", command=display_account).pack(side="left", padx=6)

    # Add account section
    add_card = ttk.Frame(wrap, style="Card.TFrame", padding=12)
    add_card.pack(fill="x", pady=(2, 0))

    ttk.Label(add_card, text="Add New Account", style="SubTitle.TLabel").pack(anchor="w", pady=(0, 8))

    grid = ttk.Frame(add_card, style="Card.TFrame")
    grid.pack(fill="x")

    ttk.Label(grid, text="Account Number:", style="Label.TLabel").grid(row=0, column=0, sticky="w", pady=4)
    add_acc_no = ttk.Entry(grid, width=28)
    add_acc_no.grid(row=0, column=1, sticky="w", padx=8)

    ttk.Label(grid, text="Name:", style="Label.TLabel").grid(row=1, column=0, sticky="w", pady=4)
    add_name = ttk.Entry(grid, width=28)
    add_name.grid(row=1, column=1, sticky="w", padx=8)

    ttk.Label(grid, text="Balance:", style="Label.TLabel").grid(row=2, column=0, sticky="w", pady=4)
    add_balance = ttk.Entry(grid, width=28)
    add_balance.grid(row=2, column=1, sticky="w", padx=8)

    ttk.Label(grid, text="Account Type (Savings/Checking):", style="Label.TLabel").grid(row=3, column=0, sticky="w", pady=4)
    add_type = ttk.Entry(grid, width=28)
    add_type.grid(row=3, column=1, sticky="w", padx=8)

    def add_account():
        acc_no = add_acc_no.get().strip()
        name = add_name.get().strip()
        balance = add_balance.get().strip()
        acc_type = add_type.get().strip().capitalize()

        if not acc_no or not name or not balance or not acc_type:
            messagebox.showwarning("Warning", "Please fill all fields!")
            return

        if not acc_no.isdigit():
            messagebox.showerror("Error", "Account Number must be numeric!")
            return

        if acc_no in accounts:
            messagebox.showerror("Error", "Account already exists!")
            return

        if not re.fullmatch(r"[A-Za-z ]+", name):
            messagebox.showerror("Error", "Name can only contain letters and spaces!")
            return

        try:
            balance = float(balance)
            if balance < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Balance must be a positive number!")
            return

        if acc_type not in ["Savings", "Checking"]:
            messagebox.showerror("Error", "Account Type must be 'Savings' or 'Checking'!")
            return

        accounts[acc_no] = {"name": name, "balance": balance, "type": acc_type}
        messagebox.showinfo("Success", f"Account {acc_no} added successfully!")

        add_acc_no.delete(0, tk.END)
        add_name.delete(0, tk.END)
        add_balance.delete(0, tk.END)
        add_type.delete(0, tk.END)
        add_acc_no.focus()

    ttk.Button(add_card, text="Add Account", style="Accent.TButton", command=add_account).pack(anchor="e", pady=(10, 0))

    return wrap


# ============================================================
# ========================= DASHBOARD ========================
# ============================================================
def build_dashboard(parent):
    """
    Returns a frame with:
      - Account detail inputs
      - Net banking choice
      - Buttons to show LAB2/LAB3/LAB4/LAB5 summaries
    """
    wrap = ttk.Frame(parent, padding=(10, 10, 10, 10))

    title = ttk.Label(wrap, text="SmartBankr Dashboard", style="SectionTitle.TLabel")
    title.pack(anchor="w", pady=(0, 8))

    card = ttk.Frame(wrap, style="Card.TFrame", padding=12)
    card.pack(fill="x")

    grid = ttk.Frame(card, style="Card.TFrame")
    grid.pack(fill="x")

    entries = {}

    def add_row(r, label, key, width=30):
        ttk.Label(grid, text=label, style="Label.TLabel").grid(row=r, column=0, sticky="w", pady=4)
        e = ttk.Entry(grid, width=width)
        e.grid(row=r, column=1, sticky="w", padx=8)
        entries[key] = e

    add_row(0, "Account Holder Name:", "name")
    add_row(1, "Age:", "age")
    add_row(2, "Account Type (Savings/Checking):", "type")
    add_row(3, "Account Number:", "acc_no")
    add_row(4, "Current Balance (₹):", "balance")
    add_row(5, "Recent Transactions (₹, comma-separated):", "tx", width=38)

    # Net banking
    ttk.Label(grid, text="Net Banking Active?", style="Label.TLabel").grid(row=6, column=0, sticky="w", pady=6)
    net_banking_var = tk.StringVar(value="no")
    rb_wrap = ttk.Frame(grid, style="Card.TFrame")
    rb_wrap.grid(row=6, column=1, sticky="w", padx=8)
    ttk.Radiobutton(rb_wrap, text="Yes", value="yes", variable=net_banking_var).pack(side="left", padx=(0, 8))
    ttk.Radiobutton(rb_wrap, text="No", value="no", variable=net_banking_var).pack(side="left")

    # Action buttons
    btns = ttk.Frame(card, style="Card.TFrame")
    btns.pack(fill="x", pady=(10, 0))

    ttk.Button(btns, text="Show LAB2 Summary", style="Primary.TButton",
               command=lambda: validate_and_submit(entries, net_banking_var, "lab2")).pack(side="left", padx=(0, 8))
    ttk.Button(btns, text="Show LAB3 (Lists)", style="Primary.TButton",
               command=lambda: validate_and_submit(entries, net_banking_var, "lab3")).pack(side="left", padx=8)
    ttk.Button(btns, text="Show LAB4 (Tuples + Lists)", style="Primary.TButton",
               command=lambda: validate_and_submit(entries, net_banking_var, "lab4")).pack(side="left", padx=8)
    ttk.Button(btns, text="Show LAB5 (Sets + Lists)", style="Primary.TButton",
               command=lambda: validate_and_submit(entries, net_banking_var, "lab5")).pack(side="left", padx=8)

    return wrap


# ============================================================
# ===================== AUTH WINDOWS =========================
# ============================================================
def show_register(root, on_success):
    register_window = tk.Toplevel(root)
    register_window.title("SmartBankr Registration")
    register_window.geometry("320x220")
    register_window.resizable(False, False)

    container = ttk.Frame(register_window, padding=16)
    container.pack(fill="both", expand=True)

    ttk.Label(container, text="Create Username:", style="Label.TLabel").pack(anchor="w", pady=(0, 4))
    reg_username = ttk.Entry(container, width=28)
    reg_username.pack(anchor="w", pady=(0, 8))

    ttk.Label(container, text="Create Password:", style="Label.TLabel").pack(anchor="w", pady=(0, 4))
    reg_password = ttk.Entry(container, show="*", width=28)
    reg_password.pack(anchor="w", pady=(0, 12))

    def register():
        global registered_credentials
        username = reg_username.get().strip()
        password = reg_password.get().strip()
        if not username or not password:
            messagebox.showerror("Error", "Username and password cannot be empty.")
            return
        registered_credentials = (username, password)
        messagebox.showinfo("Success", f"User '{username}' registered successfully!")
        register_window.destroy()
        on_success()

    ttk.Button(container, text="Register", style="Accent.TButton", command=register).pack(anchor="e")


def show_login(root, on_success):
    login_window = tk.Toplevel(root)
    login_window.title("SmartBankr Login")
    login_window.geometry("320x220")
    login_window.resizable(False, False)

    container = ttk.Frame(login_window, padding=16)
    container.pack(fill="both", expand=True)

    ttk.Label(container, text="Username:", style="Label.TLabel").pack(anchor="w", pady=(0, 4))
    username_entry = ttk.Entry(container, width=28)
    username_entry.pack(anchor="w", pady=(0, 8))

    ttk.Label(container, text="Password:", style="Label.TLabel").pack(anchor="w", pady=(0, 4))
    password_entry = ttk.Entry(container, show="*", width=28)
    password_entry.pack(anchor="w", pady=(0, 12))

    def check_login():
        username = username_entry.get().strip()
        password = password_entry.get().strip()
        if registered_credentials is None:
            messagebox.showerror("Error", "No user registered yet. Please register first.")
            login_window.destroy()
            show_register(root, on_success)
            return
        if (username, password) == registered_credentials:
            messagebox.showinfo("Login Success", f"Welcome {username} to SmartBankr!")
            login_window.destroy()
            on_success()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    ttk.Button(container, text="Login", style="Primary.TButton", command=check_login).pack(anchor="e")


# ============================================================
# ===================== MAIN APPLICATION =====================
# ============================================================
def launch_main_app(root):
    # Replace landing with notebook/main interface
    for child in root.winfo_children():
        child.destroy()

    # Notebook Tabs
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=12, pady=12)

    # Tabs
    dash_tab = ttk.Frame(notebook)
    acct_tab = ttk.Frame(notebook)

    notebook.add(dash_tab, text="Dashboard")
    notebook.add(acct_tab, text="Account Manager")

    # Build content
    build_dashboard(dash_tab).pack(fill="both", expand=True)
    build_account_manager(acct_tab).pack(fill="both", expand=True)

    # Status bar
    status = ttk.Label(root, text="Ready", anchor="w", style="Status.TLabel")
    status.pack(side="bottom", fill="x")


def build_landing(root):
    # Header
    header = ttk.Label(root, text="🏦 SmartBankr", style="Header.TLabel")
    header.pack(pady=(16, 6))

    sub = ttk.Label(root, text="Secure • Simple • Smart", style="SubHeader.TLabel")
    sub.pack(pady=(0, 16))

    card = ttk.Frame(root, style="Card.TFrame", padding=16)
    card.pack(padx=16, pady=8, fill="x")

    ttk.Label(card, text="Welcome! Please register or log in to continue.", style="Label.TLabel").pack(anchor="w", pady=(0, 10))

    btns = ttk.Frame(card, style="Card.TFrame")
    btns.pack(fill="x")

    ttk.Button(btns, text="Register", style="Accent.TButton",
               command=lambda: show_register(root, lambda: launch_main_app(root))).pack(side="left", padx=(0, 8))
    ttk.Button(btns, text="Login", style="Primary.TButton",
               command=lambda: show_login(root, lambda: launch_main_app(root))).pack(side="left")


def configure_styles(root):
    style = ttk.Style(root)
    # Use a clean theme
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    # Colors
    bg = "#f5f7fb"
    card_bg = "#ffffff"
    primary = "#2563eb"
    accent = "#10b981"
    text = "#1f2937"
    subtle = "#6b7280"

    root.configure(bg=bg)
    style.configure(".", background=bg, foreground=text, font=("Segoe UI", 10))
    style.configure("Header.TLabel", font=("Segoe UI", 22, "bold"), background=bg, foreground=text)
    style.configure("SubHeader.TLabel", font=("Segoe UI", 11), background=bg, foreground=subtle)
    style.configure("SectionTitle.TLabel", font=("Segoe UI", 16, "bold"), background=bg, foreground=text)
    style.configure("SubTitle.TLabel", font=("Segoe UI", 12, "bold"), background=card_bg, foreground=text)
    style.configure("Label.TLabel", background=card_bg, foreground=text)
    style.configure("Result.TLabel", background=card_bg, foreground=text)
    style.configure("Status.TLabel", background="#eef2ff", foreground="#374151", padding=(8, 4))

    style.configure("Card.TFrame", background=card_bg, relief="solid", borderwidth=1)
    style.map("Card.TFrame", background=[("active", card_bg)])

    style.configure("TEntry", fieldbackground="#ffffff", padding=4)
    style.configure("TNotebook", background=bg, tabposition="n")
    style.configure("TNotebook.Tab", padding=(12, 6))
    style.map("TNotebook.Tab", background=[("selected", "#e5e7eb")])

    style.configure("Primary.TButton", background=primary, foreground="#ffffff")
    style.map("Primary.TButton",
              background=[("active", "#1d4ed8")], foreground=[("active", "#ffffff")])

    style.configure("Accent.TButton", background=accent, foreground="#ffffff")
    style.map("Accent.TButton",
              background=[("active", "#059669")], foreground=[("active", "#ffffff")])


def main():
    root = tk.Tk()
    root.title("SmartBankr - Unified Lab System")
    root.geometry("720x580")
    root.minsize(700, 560)

    configure_styles(root)
    build_landing(root)

    root.mainloop()


if __name__ == "__main__":
    main()
