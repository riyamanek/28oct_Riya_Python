'''<p>Finish 'train_timetable.py' with a function `fare(route)` that returns the fare rounded to 2 
decimals: distance x ₹1.20 for non-AC and distance x ₹2.10 for AC. Print a fare table with train 
name, from city, to city and fare for all 6 routes. Test `reschedule` with index 2 and index 8 and
paste all outputs as a comment at the end of the file.</p>'''

routes=(
    ("Gujarat Express", "Ahmedabad", "Mumbai", "06:00", 490, True),
    ("Saurashtra Express", "Rajkot", "Surat", "07:30", 420, False),
    ("Sabarmati Express", "Delhi", "Jaipur", "08:15", 310, True),
    ("Intercity Express", "Vadodara", "Ahmedabad", "10:00", 110, False),
    ("Rajdhani Express", "Mumbai", "Delhi", "16:30", 1380, True),
    ("Somnath Express", "Rajkot", "Ahmedabad", "20:00", 215, False)
)

def fare(route):
    if route[5]==True:
        return round(route[4]*2.10,2)
    else:
        return round(route[4]*1.20,2)
print("======Fare Table======")

for i in routes:
    print(f"{i[0]}|{i[1]}|{i[2]}|₹{fare(i)}")

def reschedule(routes,index,new_time):
    if index <0 or index >=len(routes):
        print("Invalid route number")
        return routes
    routes_list=list(routes)
    select_route=list(routes_list[index])
    select_route[3]=new_time
    routes_list[index]=tuple(select_route)
    return tuple(routes_list)
print("======Index 2 Reschedule======")
print(reschedule(routes,2,"10:00"))

print("======Index 8 Reschedule======")
print(reschedule(routes,8,"10:00"))