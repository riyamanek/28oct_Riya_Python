'''<p>Finish 'tuition_fee_book.py' with a function `lists_to_dict(keys, values)` that returns the 
dictionary, but prints 'Lists differ in length' and returns an empty dictionary when the two lists
 have different lengths. Use it for `ledger`. Test with your 8 names and 8 fees, and with 8 names
   and 7 fees. Paste both outputs as a comment at the end of the file. Hint: `len()` works on lists.
   </p>'''


students = ['Riya', 'Priya', 'Diya', 'Maira',
            'Nisha', 'Kavya', 'Meera', 'Jiya']

fees = [1500, 2000, 1200, 1800, 2500, 1000, 1600, 1400]

status = ['Paid', 'Pending', 'Paid', 'Pending',
          'Paid', 'Paid', 'Pending', 'Pending']

def lists_to_dict(keys, values):

    if len(keys) != len(values):
        print("Lists differ in length")
        return {}

    result = {}

    for i in range(len(keys)):
        result[keys[i]] = values[i]

    return result


fee_book = lists_to_dict(students, fees)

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


print("\nTest 1: Same length lists")

result1 = lists_to_dict(students, fees)
print(result1)


print("\nTest 2: Different length lists")

short_fees = [1500, 2000, 1200, 1800, 2500, 1000, 1600]

result2 = lists_to_dict(students, short_fees)
print(result2)

