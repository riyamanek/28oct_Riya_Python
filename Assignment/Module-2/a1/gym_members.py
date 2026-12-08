'''Create a file named 'gym_members.py' with a list called `members` holding
 6 member records for a fictional gym in Ahmedabad. Each record is itself
  a list of mixed types: name (string), age (integer), city (string),
 monthly fee in ₹ (number) and active status (True or False).
 Print one line per member showing every field, reading each field by
 its index.</p>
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
    print(
        listmember[i][0],
        listmember[i][1],
        listmember[i][2],
        listmember[i][3],
        listmember[i][4],
        )