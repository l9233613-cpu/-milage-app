import tkinter as tk        # enable user to use the tkinter library for creating the GUI
from tkinter import Frame, ttk, messagebox, simpledialog # import the necessary modules from tkinter for creating the GUI components and displaying message boxes and dialogs
import json                    # import json module to handle account data storage in a JSON file
from pathlib import Path
from turtle import title  # import title from turtle module to set the title of the login screen


class CarMileApp:     #creating an application class for the Car Mile App GUI
    def __init__(self, root):   #initialize the application and set up the main window and load accounts from the JSON file
        self.root = root        #size of the json file and the current user details
        self.root.title("Car Mile App") # title of the main canvas
        self.root.geometry("500x400")   #size of the main canvas
        self.root.resizable(False, False) # prevent resizing of the main canvas
        
        self.accounts_file = Path("accounts.json") # path to the JSON file that will store user account information
        self.current_user = None# variable to keep track of the currently logged-in user
        self.accounts = {}      # dictionary to store accounts
        self.load_accounts()    # load existing accounts from the JSON file
        
        self.show_login_screen()  # show the initial login screen

    def load_accounts(self):    #enable to load existing accounts from the JSON file when the application starts and store them in a dictionary for easy access during login and account creation
        if self.accounts_file.exists():
            with open(self.accounts_file, 'r') as f# open the JSON file in read mode and load the account data into the accounts dictionary:
                self.accounts = json.load(f)
        else:
            self.accounts = {}

    def save_accounts(self):
        with open(self.accounts_file, 'w') as f:
            json.dump(self.accounts, f)

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login_screen(self):
        self.clear_window()
        subtitle = ttk.Label(self.root, text="Please verify to continue", font=("Arial", 10), foreground='green', background='black')
        subtitle.pack(pady=10)
        
        btn_yes = ttk.Button(self.root, text="Yes, I Verify", command=self.show_account_screen)
        btn_yes.pack(pady=10, fill="x")
        
        btn_no = ttk.Button(self.root, text="No, Exit", command=self.root.quit)
        btn_no.pack(pady=5, fill="x")

    def show_account_screen(self):# defining the method to show the account screen where users can log in or create an account
        self.clear_window()    # clear the current window to display the account screen
        
        frame = ttk.Frame(self.root, padding="20") # main canvas for the account login and creation screen with padding around it
        frame.pack(expand=True, fill="both") # pack the frame to expand and fill the available space in the main window
        
        title = ttk.Label(frame, text="Account", font=("Arial", 14, "bold")) # label details for login and account creation screen with font size and style
        title.pack(pady=10) # size of label and padding around it
        
        ttk.Label(frame, text="Username:").pack(pady=5, anchor="w")# label for the username entry field with padding and left alignment
        username_entry = ttk.Entry(frame, width=40)#size of label
        username_entry.pack(pady=5)#size of entry field
        
        ttk.Label(frame, text="Password:").pack(pady=5, anchor="w")#
        password_entry = ttk.Entry(frame, width=40, show="*")
        password_entry.pack(pady=5)
        
        def verify_or_create():# function to verify the user's login credentials or create a new account if the username does not exist
            username = username_entry.get().strip()#fech the username and confirm
            password = password_entry.get().strip()
            
            if not username or not password:# check if the username or password fields are empty and show an error message if they are
                messagebox.showerror("Error", "Username and password cannot be empty")#warning message if the username or password fields are empty
                return
            
            if username in self.accounts:#confirm previous acccount and reconnecting to the main menu if the username and password match an existing account
                if self.accounts[username] == password:
                    self.current_user = username
                    messagebox.showinfo("Success", f"Welcome back, {username}!")
                    self.show_main_menu()
                else:
                    messagebox.showerror("Error", "Incorrect password")
            else:
                self.accounts[username] = password#enable creation of a new account for a new username and save the account information to the JSON file
                self.save_accounts()
                self.current_user = username
                messagebox.showinfo("Success", f"Account '{username}' created!")
                self.show_main_menu()
        
        btn_verify = ttk.Button(frame, text="Login/Create Account", command=verify_or_create) #option button for login or creation of new account
        btn_verify.pack(pady=20, fill="x")
        
        btn_back = ttk.Button(frame, text="Back", command=self.show_login_screen)
        btn_back.pack(pady=5, fill="x")

    def show_main_menu(self):
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(expand=True, fill="both")
        
        title = ttk.Label(frame, text=f"Hello, {self.current_user}!", font=("Arial", 14, "bold"), foreground='blue', background='lightgray')
        title.pack(pady=10)
        
        subtitle = ttk.Label(frame, text="Select an option:", font=("Arial", 10), foreground='black', background='lightgray')
        subtitle.pack(pady=10)
        
        btn_mileage = ttk.Button(frame, text="Mileage Calculator", command=self.show_mileage_calculator)
        btn_mileage.pack(pady=10, fill="x")
        
        btn_gps = ttk.Button(frame, text="GPS Location Route", command=self.show_gps_route)
        btn_gps.pack(pady=10, fill="x")
        
        btn_logout = ttk.Button(frame, text="Logout", command=self.show_login_screen)
        btn_logout.pack(pady=20, fill="x")

    def show_mileage_calculator(self):
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(expand=True, fill="both")
        
        title = ttk.Label(frame, text="Mileage Calculator", font=("Arial", 14, "bold"))
        title.pack(pady=10)
        
        ttk.Label(frame, text="Distance (km):").pack(pady=5, anchor="w")
        distance_entry = ttk.Entry(frame, width=40)
        distance_entry.pack(pady=5)
        
        ttk.Label(frame, text="Fuel Used (liters):").pack(pady=5, anchor="w")
        fuel_entry = ttk.Entry(frame, width=40)
        fuel_entry.pack(pady=5)
        
        result_var = tk.StringVar()
        result_label = ttk.Label(frame, textvariable=result_var, font=("Arial", 10, "bold"), foreground="green")
        result_label.pack(pady=10)
        
        def calculate():
            try:
                distance = float(distance_entry.get())
                fuel = float(fuel_entry.get())
                
                if distance <= 0 or fuel <= 0:
                    messagebox.showerror("Error", "Distance and fuel must be positive values")
                    return
                
                km_per_liter = distance / fuel
                mpg = km_per_liter * 2.35214583
                
                result_var.set(f"Efficiency: {km_per_liter:.2f} km/l ({mpg:.2f} mpg)")
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numbers")
        
        btn_calculate = ttk.Button(frame, text="Calculate", command=calculate)
        btn_calculate.pack(pady=10, fill="x")
        
        btn_back = ttk.Button(frame, text="Back to Menu", command=self.show_main_menu)
        btn_back.pack(pady=5, fill="x")

    def show_gps_route(self):
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(expand=True, fill="both")
        
        title = ttk.Label(frame, text="GPS Location Route", font=("Arial", 14, "bold"))
        title.pack(pady=10)
        
        ttk.Label(frame, text="Start Location:").pack(pady=5, anchor="w")
        start_entry = ttk.Entry(frame, width=40)
        start_entry.pack(pady=5)
        
        ttk.Label(frame, text="Destination:").pack(pady=5, anchor="w")
        dest_entry = ttk.Entry(frame, width=40)
        dest_entry.pack(pady=5)
        
        result_var = tk.StringVar()
        result_label = ttk.Label(frame, textvariable=result_var, font=("Arial", 10), justify="left")
        result_label.pack(pady=10, fill="both")
        
        def calculate_route():
            start = start_entry.get().strip()
            dest = dest_entry.get().strip()
            
            if not start or not dest:
                messagebox.showerror("Error", "Both locations are required")
                return
            
            location_distance_map = {
                'new york': 0,
                'los angeles': 3944,
                'chicago': 790,
                'dallas': 1385,
                'san francisco': 4132,
                'boston': 215,
                'seattle': 4850,
                'denver': 1780,
                'miami': 1280,
            }
            
            start_key = start.lower().split()[0]
            dest_key = dest.lower().split()[0]
            
            if start_key in location_distance_map and dest_key in location_distance_map:
                distance = abs(location_distance_map[dest_key] - location_distance_map[start_key])
            else:
                distance = len(start) * len(dest) / 10
            
            result_text = f"Route: {start} → {dest}\nEstimated Distance: {distance:.2f} km"
            result_var.set(result_text)
        
        btn_calculate = ttk.Button(frame, text="Calculate Route", command=calculate_route)
        btn_calculate.pack(pady=10, fill="x")
        
        btn_back = ttk.Button(frame, text="Back to Menu", command=self.show_main_menu)
        btn_back.pack(pady=5, fill="x")


if __name__ == "__main__":
    root = tk.Tk()
    app = CarMileApp(root)
    root.mainloop()
