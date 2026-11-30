# ========================================================================================
# Program Name    : Country & Their Capitals and Student CGPA
# Purpose         : Manage country-capital data and store student CGPA
# Language        : Python 3
# Concepts Used   : Dictionary and File Handling
# ========================================================================================
# PROJECT DESCRIPTION
# ========================================================================================
# A menu-driven Python 3 console application combining two interactive management tools:
#   - Countries & Capitals: Stores country-capital pairs in a dictionary for quick lookup
#     and saves all entries to an external text file (`country.txt`).
#   - Student CGPA Manager: Manages student records in a dictionary, supporting formatted
#     display, validated CGPA additions (0.0 - 4.0), and record removal.
# Built using Python dictionaries, file handling, loops, and input validation.

# ===================== FUNCTION =====================
def question_1():
    # Create empty dictionary to store country and capital
    countris_capital = {}

    # Open file to store country and capital data
    countries_file = open("country.txt", "w")

    # Display program title
    print("\n🌟 WELCOME TO COUNTRIES AND CAPITAL CITY 🌟")
    print("===========================================\n")

    # Take first country and capital input
    country_name = input("👉 Enter country name: ")
    capital_name = input("👉 Enter capital city: ")

    # Store data in dictionary and file
    countris_capital[country_name] = capital_name
    countries_file.write(country_name + " : " + capital_name + "\n")
    print("\n✅ The Country is added successfully.\n")

    # Loop for Question 1 menu
    while True:
        print("👉 Choose among the three options:")
        print("1: Add another country")
        print("2: Find a country")
        print("3: Exit Question 1")
        print("-----------------")

        # Get user choice
        choice = input("👉 Enter your choice (1 / 2 / 3): ")

        # Option 1: Add new country
        if choice == "1":
            country_name = input("👉 Enter the country name: ")
            capital_name = input("👉 Enter the capital city: ")

            countris_capital[country_name] = capital_name
            countries_file.write(country_name + " : " + capital_name + "\n")
            print("\n🎉 Country added successfully.\n")

        # Option 2: Find country capital
        elif choice == "2":
            find_country = input("👉 Enter country name to find its capital: ")

            if find_country in countris_capital:
                print(f"\n✅ The capital city of {find_country} is {countris_capital[find_country]}\n")
            else:
                print("\n⚠ Country does not exist.\n")

        # Option 3: Exit Question 1
        elif choice == "3":
            print("\n✅ Exiting Question 1...\n")
            break

        # Invalid option handling
        else:
            print("\n❌ Invalid choice.\n")

    # Close file after finishing Question 1
    countries_file.close()
    print("📝 File closed successfully.\n")


# ===================== QUESTION 2 FUNCTION =====================
def question_2():
    # Display title for student CGPA program
    print("\n🌟 WELCOME TO STUDENTS CGPA PROGRAM 🌟")
    print("=====================================\n")

    # Dictionary containing students and their CGPA
    student_dictionary = {
        "Bekan": 3.95,
        "Bikiltu": 3.90,
        "Meron": 3.89,
        "John": 3.82}

    # Loop for Question 2 menu
    while True:
        print("\n🌟 OPTIONS 🌟")
        print("-----------------")
        print("P: Print all students and CGPA")
        print("A: Add a new student")
        print("R: Remove a student")
        print("E: Exit Question 2")
        print("-----------------")

        # Get user choice
        choice = input("👉 Enter your choice (P/A/R/E): ")
        # Print all students
        if choice.lower() == "p":
            print("\n%-20s | %-6s" % ("Student Name", "CGPA"))
            print("--------------------+-------")
            for student in student_dictionary:
                print("%-20s | %-6.2f" % (student, student_dictionary[student]))

        # Add a new student
        elif choice.lower() == "a":
            new_student = input("👉 Enter student name: ")

            if new_student in student_dictionary:
                print("\n⚠ Student already exists.")
            else:
                while True:
                    cgpa_input = input("👉 Enter CGPA (0.0 - 4.0): ")

                    if cgpa_input.replace('.', '', 1).isdigit():
                        cgpa_value = float(cgpa_input)
                        if 0.0 <= cgpa_value <= 4.0:
                            student_dictionary[new_student] = cgpa_value
                            print("\n🎉 Student added successfully.")
                            break
                        else:
                            print("❌ CGPA must be between 0.0 and 4.0.")
                    else:
                        print("❌ Invalid number.")

        # Remove a student
        elif choice.lower() == "r":
            remove_student = input("👉 Enter student name to remove: ")

            if remove_student in student_dictionary:
                del student_dictionary[remove_student]
                print("\n🎉 The Student is removed successfully.")
            else:
                print("\n⚠ Student not found.")

        # Exit Question 2
        elif choice.lower() == "e":
            print("\n📝 Exiting Question 2...\n")
            break

        # Invalid option
        else:
            print("\n❌ Invalid choice.")


# ===================== MAIN MENU FUNCTION =====================
def main_menu():
    # Main menu loop
    while True:
        print("\n🌟 MAIN MENU 🌟")
        print("=================")
        print("1: Question 1 (Countries & Capitals)")
        print("2: Question 2 (Student CGPA)")
        print("3: Exit Program")
        print("=================")

        # Get user choice
        main_choice = input("👉 Enter your choice (1 / 2 / 3): ")

        # Call Question 1
        if main_choice == "1":
            question_1()

        # Call Question 2
        elif main_choice == "2":
            question_2()

        # Exit program
        elif main_choice == "3":
            print("\n🎉 Program terminated. Goodbye!")
            break

        # Invalid choice handling
        else:
            print("\n❌ Invalid choice. Please try again.")


# ===================== PROGRAM START =====================
# Call main menu to start the program
main_menu()
