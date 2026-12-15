'''<p>Combine the two dictionaries in 'tuition_fee_book.py' into one nested dictionary `ledger`, 
where each student maps to {'fee': ..., 'status': ...}. Build it with a loop over `fee_book.items()`
. Print the total pending amount in ₹ and the number of students who have paid.</p>
'''


students = ['Riya', 'Priya', 'Diya', 'Maira',
            'Nisha', 'Kavya', 'Meera', 'Jiya']

fees = [1500, 2000, 1200, 1800, 2500, 1000, 1600, 1400]

fee_book = dict(zip(students, fees))

status = ['Paid', 'Pending', 'Paid', 'Pending',
          'Paid', 'Paid', 'Pending', 'Pending']

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

ledger = {}

for name, fee in fee_book.items():
    ledger[name] = {
        'fee': fee,
        'status': paid_status[name]
    }

print("Tuition Fee Ledger:")

for name, details in ledger.items():
    print(name, ":", details)

pending_amount = 0
paid_count = 0

for name, details in ledger.items():
    if details['status'] == 'Pending':
        pending_amount = pending_amount + details['fee']

    if details['status'] == 'Paid':
        paid_count = paid_count + 1

print("\nTotal pending amount: ₹", pending_amount)
print("Number of students paid:", paid_count)
