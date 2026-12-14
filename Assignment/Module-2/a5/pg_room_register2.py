'''<p>Extend 'pg_room_register.py' to update values in place: raise the rent of every room with
 sharing 1 by 10% (rounded to a whole rupee with `round()`), change the occupant of 'R103' to a 
 new name, and set one occupied room's occupant back to None. Print the register before and after
 the changes. Hint: A nested value needs two keys, like `rooms['R103']['occupant'] = 'Meera'`.
</p>
'''

rooms = [
    {'room': 'R101', 'occupant': 'Riya', 'rent': 5000, 'sharing': 1},
    {'room': 'R102', 'occupant': None, 'rent': 4000, 'sharing': 2},
    {'room': 'R103', 'occupant': 'Priya', 'rent': 6000, 'sharing': 2},
    {'room': 'R104', 'occupant': 'Mihir', 'rent': 7000, 'sharing': 1},
    {'room': 'R105', 'occupant': 'Diya', 'rent': 8000, 'sharing': 3},
    {'room': 'R106', 'occupant': 'Kabir', 'rent': 9000, 'sharing': 1}
]
print("Before Changes:")
for i in rooms:
    print(i)


for i in rooms:
    if i['sharing']==1:
        i['rent']=round(i['rent']*1.10)
    if i['room']=='R103':
        i['occupant']="Meera"    
    if i['room']=='R104':
        i['occupant']=None    

print("\nAfter Changes:")
for i in rooms:
    print(i)
