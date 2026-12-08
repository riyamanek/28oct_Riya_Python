'''<p>Add a clean-up step to 'gym_members.py' that removes every inactive member from `members` 
using `remove()`, then removes the record at index 0 using `pop()` and prints it as 'Removed: ...'. 
Make at least 2 members inactive before testing. Hint: Removing items while looping over the same list
skips elements, so loop over a copy such as `members[:]` or first collect the records to remove.</p>
'''

listmember=[
    ['Riya',20,'Ahmedabad',2000,True],
    ['Priya',21,'Ahmedabad',1500,True],
    ['Maira',18,'Rajkot',1000,False],
    ['Diya', 22, "Ahmedabad", 1300, True],
    ['Nisha', 28, "Ahmedabad", 1700, False],
    ['Kabir',24,'Rajkot',1500,True]
]

for listmembers in listmember:
    if listmembers[4]==False:
        listmember.remove(listmembers)

removed=listmember.pop(0)
print("Remove:-",removed)
print("Remaining Members:-",listmember)

