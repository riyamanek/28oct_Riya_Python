'''<p>Add `issue_book(register, member, title, issue_day)` and `books_of(register, member)` to 
'library_utils.py'. `issue_book` appends a dictionary with those four details to the `register` 
list, and `books_of` returns the titles issued to that member. In 'library_main.py', bring them 
in with `from library_utils import issue_book, books_of`, issue 5 books to 3 invented members and 
print each member's titles.</p>
'''
import library_utils
late = library_utils.days_late(10, 31)
fine = library_utils.fine_amount(late)
print("Late Days:", late)
print("Total Fine: ₹", fine)
