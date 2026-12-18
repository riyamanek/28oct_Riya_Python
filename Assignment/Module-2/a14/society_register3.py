'''<p>Finish 'society_register.py' with a report that loops through `register.items()` and the 
flats inside each wing. For every wing, print the flats, the total dues, the total paid and the
 outstanding amount, followed by the outstanding amount for the whole society. Run it on your 6 
 flats and 5 payments and paste the output as a comment at the end of the file. Hint: A flat with 
 no payments yet has no 'payments' key, so check `'payments' in details` first.</p>
 '''

def add_flat(register, wing, flat, owner, due):
    if wing not in register:
        register[wing] = {}
    register[wing][flat] = {'owner': owner, 'due': due}
def record_payment(register, wing, flat, month, amount):
    if wing in register and flat in register[wing]:
        if 'payments' not in register[wing][flat]:
            register[wing][flat]['payments'] = {}

        register[wing][flat]['payments'][month] = amount
    else:
        print("Flat not found")
register = {}
add_flat(register, 'A', '101', 'Riya', 2000)
add_flat(register, 'A', '102', 'Priya', 1500)
add_flat(register, 'A', '103', 'Diya', 1000)
add_flat(register, 'B', '201', 'Maira', 2500)
add_flat(register, 'B', '202', 'Nisha', 1800)
add_flat(register, 'B', '203', 'Kavya', 1200)
record_payment(register, 'A', '101', 'January', 1000)
record_payment(register, 'A', '101', 'February', 1000)
record_payment(register, 'A', '102', 'January', 1500)
record_payment(register, 'B', '201', 'January', 2000)
record_payment(register, 'C', '301', 'January', 500)
society_outstanding = 0
for wing, flats in register.items():
    total_due = 0
    total_paid = 0
    print("\nWing:", wing)
    for flat, details in flats.items():
        print("Flat:", flat)
        print("Owner:", details['owner'])
        due = details['due']
        total_due = total_due + due
        paid = 0
        if 'payments' in details:
            paid = sum(details['payments'].values())
        total_paid = total_paid + paid
        outstanding = due - paid
        print("Due:", due)
        print("Paid:", paid)
        print("Outstanding:", outstanding)
    wing_outstanding = total_due - total_paid
    society_outstanding = society_outstanding + wing_outstanding
    print("Total Due:", total_due)
    print("Total Paid:", total_paid)
    print("Wing Outstanding:", wing_outstanding)
print("\nTotal Society Outstanding:", society_outstanding)
