'''<p>Write a function `reschedule(routes, index, new_time)` in 'train_timetable.py' that returns 
a new `routes` tuple in which only the route at that index has the new departure time. If the index
 is not valid, print 'Invalid route number' and return `routes` unchanged. Print the old and new 
 tuples to show the change. Constraint: Do not assign to a tuple; convert with `list()` and back 
 with `tuple()`.</p>
'''

routes=(
    ("Gujarat Express", "Ahmedabad", "Mumbai", "06:00", 490, True),
    ("Saurashtra Express", "Rajkot", "Surat", "07:30", 420, False),
    ("Sabarmati Express", "Delhi", "Jaipur", "08:15", 310, True),
    ("Intercity Express", "Vadodara", "Ahmedabad", "10:00", 110, False),
    ("Rajdhani Express", "Mumbai", "Delhi", "16:30", 1380, True),
    ("Somnath Express", "Rajkot", "Ahmedabad", "20:00", 215, False)
)

def reschedule(routes,index,new_time):
    if index <0 or index >=len(routes):
        print("Invalid route number")
        return routes
    routes_list=list(routes)
    select_route=list(routes_list[index])
    select_route[3]=new_time
    routes_list[index]=tuple(select_route)
    return tuple(routes_list)

print("======Old Routes======")
print(routes)

new_routes=reschedule(routes,2,"10:00")
print("======New Routes======")
print(new_routes)