'''<p>Create 'tuition_fee_book.py' with two lists of 8 entries for a fictional tuition class: 
`students` (names) and `fees` (monthly fee in ₹, between 800 and 2,500). Use `zip()` to convert
 them into a dictionary named `fee_book`, then loop with `items()` and print one 'name: ₹fee' line
  per student.</p>'''

students=['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace', 'Hannah']
fees=[1200, 1500, 800, 2000, 2500, 1800, 2200, 1600]

fee_book=dict(zip(students, fees))
for name, fee in fee_book.items():
    print(f"{name}: ₹{fee}")