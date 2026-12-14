'''<p>Create a file named 'train_timetable.py' with a tuple `routes` holding 6 route tuples.
 Each route is a mixed tuple: train name (a fictional name), from city, to city, departure time 
 as an 'HH:MM' string, distance in km (integer) and AC available (True or False). Use real Indian
 cities. Print each route as one readable line.</p>
'''

routes = (
    ("Gujarat Express", "Ahmedabad", "Mumbai", "06:00", 490, True),
    ("Saurashtra Express", "Rajkot", "Surat", "07:30", 420, False),
    ("Sabarmati Express", "Delhi", "Jaipur", "08:15", 310, True),
    ("Intercity Express", "Vadodara", "Ahmedabad", "10:00", 110, False),
    ("Rajdhani Express", "Mumbai", "Delhi", "16:30", 1380, True),
    ("Somnath Express", "Rajkot", "Ahmedabad", "20:00", 215, False)
)

for i in routes:
    print(i)