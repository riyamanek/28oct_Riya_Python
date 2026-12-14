'''<p>Extend 'train_timetable.py' to use slicing. For every route, print the two cities with `route
[1:3]` and the last two fields with `route[-2:]`. Then print the first three routes with `
routes[:3]` and every second route with a step of 2. Hint: The end index of a slice is excluded,
 so `route[1:3]` stops before index 3.</p>
'''

routes =(
    ("Gujarat Express", "Ahmedabad", "Mumbai", "06:00", 490, True),
    ("Saurashtra Express", "Rajkot", "Surat", "07:30", 420, False),
    ("Sabarmati Express", "Delhi", "Jaipur", "08:15", 310, True),
    ("Intercity Express", "Vadodara", "Ahmedabad", "10:00", 110, False),
    ("Rajdhani Express", "Mumbai", "Delhi", "16:30", 1380, True),
    ("Somnath Express", "Rajkot", "Ahmedabad", "20:00", 215, False)
)

print("======Two cities======")
for i in routes:
    print(i[1:3])

print("======Last Two fields======")
for i in routes:
    print(i[-2:])

print("======First Three Routes======")
print(routes[:3]) 

print("======Every Second Route======")
print(routes[::2])