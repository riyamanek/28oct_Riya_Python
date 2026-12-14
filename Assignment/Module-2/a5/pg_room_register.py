'''<p>Build a nested dictionary named `rooms` in a file named 'pg_room_register.py' for 6 rooms of 
a fictional PG in Surat. Each key is a room number such as 'R101', and each value is a dictionary
 with 'occupant' (a name or None), 'rent' (₹4,000 to ₹9,000) and 'sharing' (1, 2 or 3). Loop with
  `items()` and print one line per room showing the room, the occupant or 'Vacant', and the rent.
  </p>'''

rooms = [
    {'room': 'R101', 'occupant': 'Riya', 'rent': 5000, 'sharing': 1},
    {'room': 'R102', 'occupant': None, 'rent': 4000, 'sharing': 2},
    {'room': 'R103', 'occupant': 'Priya', 'rent': 6000, 'sharing': 2},
    {'room': 'R104', 'occupant': 'Mihir', 'rent': 7000, 'sharing': 1},
    {'room': 'R105', 'occupant': 'Diya', 'rent': 8000, 'sharing': 3},
    {'room': 'R106', 'occupant': 'Kabir', 'rent': 9000, 'sharing': 1}
]

for i in rooms:
    occupant=i['occupant']
    if occupant==None:
        occupant='vacant'
    print(i['room'],occupant,i['rent'])    



