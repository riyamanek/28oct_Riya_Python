'''<p>Add a list `status` of 8 strings, each 'Paid' or 'Pending', to 'tuition_fee_book.py'.
 Build a dictionary `paid_status` from `students` and `status` using a for loop with
   `range(len(students))` instead of `zip()`. Then print the names of all students whose 
   status is 'Pending'. Hint: Add each pair with `paid_status[students[i]] = status[i]`.</p>
'''


students = ['Riya', 'Priya', 'Diya', 'Maira',
            'Nisha', 'Kavya', 'Meera', 'Jiya']

fees = [1500, 2000, 1200, 1800, 2500, 1000, 1600, 1400]

fee_book = dict(zip(students, fees))

for name, fee in fee_book.items():
    print(name, ': ₹', fee)

status = ['Paid', 'Pending', 'Paid', 'Pending',
          'Paid', 'Paid', 'Pending', 'Pending']

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

print("\nPending students:")

for name, payment in paid_status.items():
    if payment == 'Pending':
        print(name)
