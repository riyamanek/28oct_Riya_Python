'''<p>Finish the program by adding the constant `LOAN_DAYS = 14` to 'library_utils.py' and using 
it inside `days_late`. In 'library_main.py', switch to `import library_utils as lib` and add a 
while-loop menu (1 Issue book, 2 Return book and show fine, 3 Exit). Test a return on time, a 
return 7 days late and a return 30 days late. Paste the outputs as a comment at the end of 
'library_main.py'. Hint: `as lib` gives the module a short name, used like `lib.LOAN_DAYS`.</p>
'''
import library_utils as lib
register = []
while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Issue Book")
    print("2. Return Book and Show Fine")
    print("3. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        member = input("Enter member name: ")
        title = input("Enter book title: ")
        issue_day = int(input("Enter issue day: "))
        lib.issue_book(register, member, title, issue_day)
        print("Book issued successfully!")
    elif choice == 2:
        issue_day = int(input("Enter issue day: "))
        return_day = int(input("Enter return day: "))
        late = lib.days_late(issue_day, return_day)
        fine = lib.fine_amount(late)
        print("Late Days:", late)
        print("Total Fine: ₹", fine)
    elif choice == 3:
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
