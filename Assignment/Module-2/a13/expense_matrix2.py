'''<p>Add a nested list `by_category` to 'expense_matrix.py' with 4 inner lists, each holding one 
category's 6 monthly amounts, built with a nested list comprehension. Print each category's name 
with its total. Hint: The outer comprehension runs over the column numbers `range(4)`, and the 
inner one picks `row[c]` from every row.</p>
'''
expenses = [
    [3000, 1500, 5000, 1000],
    [3500, 1200, 5000, 1500],
    [4000, 1800, 5000, 1200],
    [3200, 1500, 5000, 1800],
    [4500, 2000, 5000, 1500],
    [3800, 1700, 5000, 1300]
]
categories = ["Food", "Transport", "Rent Share", "Entertainment"]
by_category = [[row[c] for row in expenses] for c in range(4)]
for i in range(4):
    print(categories[i], "Total:", sum(by_category[i]))