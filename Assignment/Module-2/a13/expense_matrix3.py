'''<p>Build `big_expenses` in 'expense_matrix.py', a flat list of (month name, category name, 
amount) tuples for every amount above ₹5,000, using one list comprehension with two `for` clauses 
and an `if`. Print it one tuple per line. Hint: In a comprehension with two `for` clauses,
 the outer loop is written first.</p>
'''

expenses = [
    [3000, 1500, 5000, 1000],
    [3500, 1200, 5000, 1500],
    [4000, 1800, 5000, 1200],
    [3200, 1500, 5000, 1800],
    [4500, 2000, 5000, 1500],
    [3800, 1700, 5000, 1300]
]
months = ["January", "February", "March", "April", "May", "June"]
categories = ["Food", "Transport", "Rent Share", "Entertainment"]
big_expenses = [
    (months[i], categories[c], expenses[i][c])
    for i in range(6)
    for c in range(4)
    if expenses[i][c] > 5000
]
for item in big_expenses:
    print(item)