import os

# Step 0: Setup
doc_path = os.path.expanduser("~/Documents")

def register_student():
    print("\n=== Register Student ===")
    student_no = input("Student No.: ")
    last_name = input("Last Name: ")
    first_name = input("First Name: ")
    middle_initial = input("Middle Initial: ")
    program = input("Program: ")
    age = input("Age: ")
    gender = input("Gender: ")
    birthday = input("Birthday: ")
    contact_no = input("Contact No.: ")

    # Store details inside a list of strings
    data = [
        f"Student No.: {student_no}",
        f"Full Name: {last_name}, {first_name} {middle_initial}.",
        f"Program: {program}",
        f"Age: {age}",
        f"Gender: {gender}",
        f"Birthday: {birthday}",
        f"Contact No.: {contact_no}"
    ]

    # Save list into a text file in Documents
    file_name = f"{student_no}.txt"
    file_path = os.path.join(doc_path, file_name)

    try:
        with open(file_path, "w") as f:
            for line in data:
                f.write(line + "\n")
        print(f"\nStudent record for {student_no} saved successfully!")
    except Exception as e:
        print(f"X Error saving record: {e}")


import os

# --- Global Variable Setup ---
# Define the directory where student records will be saved
doc_path = "student_records" 

# Ensure the directory exists
# os.makedirs creates the directory, and exist_ok=True prevents an error if it already exists.
os.makedirs(doc_path, exist_ok=True)

# --- Function Definitions ---

def register_student():
    """Gathers student data and saves it to a text file."""
    print("\n==== Register Student ====")
    student_no = input("Student No. : ")
    last_name = input("Last Name: ")
    first_name = input("First Name: ")
    middle_initial = input("Middle Initial: ")
    program = input("Program: ")
    age = input("Age: ") 
    gender = input("Gender: ")
    birthday = input("Birthday: ")
    contact_no = input("Contact No.: ")
    
    # Structure the data to be written to the file
    # Note the change in how the full name is formatted for clarity
    data = [
        f"Student No.: {student_no}",
        f"Full Name: {last_name}, {first_name} {middle_initial}.",
        f"Program: {program}",
        f"Age: {age}",
        f"Gender: {gender}",
        f"Birthday: {birthday}",
        f"Contact No.: {contact_no}" # Corrected space and added consistency
    ]
    
    file_name = f"{student_no}.txt"
    file_path = os.path.join(doc_path, file_name)
    
    try:
        # The 'w' mode will create the file if it doesn't exist or overwrite it if it does.
        with open(file_path, "w") as f:
            for line in data:
                # FIX 1: Changed the incorrect '/n' to the correct newline character '\n'
                f.write(line + "\n") 
        
        # FIX 2: Corrected the f-string usage for the success message
        print(f"\n Student record for {student_no} saved successfully!")
        
    except Exception as e:
        print(f"\n Error saving the record: {e}")
        
def open_student_record():
    """Reads and displays a student record based on Student No."""
    print("\n=== Open Student Record ===")
    student_no = input("Enter Student No.: ")
    file_name = f"{student_no}.txt"
    file_path = os.path.join(doc_path, file_name)

    try:
        # 'r' mode for reading
        with open(file_path, "r") as f:
            print("\n--- Student Record ---")
            for line in f:
                # .strip() removes leading/trailing whitespace, including the '\n' we wrote
                print(line.strip()) 
            print("----------------------\n")
            
    except FileNotFoundError:
        print(f"\n Student record for {student_no} not found.")
    except Exception as e:
        print(f"\n Error reading file: {e}")


def main():
    """The main loop for the student record management system."""
    while True:
        print("\n===== STUDENT RECORD MENU =====")
        print("1. Register Student")
        print("2. Open Student Record")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            register_student()
        elif choice == "2":
            open_student_record()
        elif choice == "3":
            print("\n Goodbye! Thank you for using the system.\n")
            break
        else:
            print("\n Invalid choice. Please try again.")


# Run the program
# FIX 3: Corrected the typo in the main execution block
if __name__ == "__main__":
    main()