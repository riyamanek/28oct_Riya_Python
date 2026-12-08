'''<p>Extend 'gym_members.py' to update values: raise the fee of every member
 from Ahmedabad by ₹200, mark one member inactive by changing the last field
   of their record, and change the city of another member to 'Rajkot'. 
   Print the full list afterwards. Hint: In `members[2][3] = 1500`,
     the first index picks the record and the second picks the field. 
     Constraint: Change values by index; do not rebuild the list.</p>
'''

listmember=[
    ['Riya',20,'Ahmedabad',2000,True],
    ['Priya',21,'Ahmedabad',1500,True],
    ['Maira',18,'Rajkot',1000,False],
    ['Diya', 22, "Ahmedabad", 1300, True],
    ['Nisha', 28, "Ahmedabad", 1700, True],
    ['Kabir',24,'Rajkot',1500,True]
]
for i in range(6):
    if listmember[i][2]=='Ahmedabad':
        listmember[i][3]=listmember[i][3]+200
    listmember[1][4]=False
    listmember[3][2]='Rajkot'
print(listmember)    

