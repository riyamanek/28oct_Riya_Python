'''<p>Finish 'pg_room_register.py' by asking the user for a room number and printing that room's 
occupant and monthly bill, or 'Vacant' for a vacant room. Test with a vacant room, an occupied 
room with all three meals, and 'R999', which must print 'Room not found'. Paste the three outputs
 as a comment at the end of the file. Hint: Check `if room in rooms:` before reading the key.
 Constraint: Do not use try/except.</p>'''

rooms = [
    {'room': 'R101', 'occupant': 'Riya', 'rent': 5500, 'sharing': 1,
     'meals': {'breakfast': True, 'lunch': True, 'dinner': True}},

    {'room': 'R102', 'occupant': None, 'rent': 4000, 'sharing': 2,
     'meals': {'breakfast': True, 'lunch': False, 'dinner': False}},

    {'room': 'R103', 'occupant': 'Meera', 'rent': 6000, 'sharing': 2,
     'meals': {'breakfast': True, 'lunch': True, 'dinner': True}},

    {'room': 'R104', 'occupant': 'Mihir', 'rent': 7700, 'sharing': 1,
     'meals': {'breakfast': False, 'lunch': False, 'dinner': False}},

    {'room': 'R105', 'occupant': 'Diya', 'rent': 8000, 'sharing': 3,
     'meals': {'breakfast': True, 'lunch': True, 'dinner': False}},

    {'room': 'R106', 'occupant': None, 'rent': 9900, 'sharing': 1,
     'meals': {'breakfast': True, 'lunch': False, 'dinner': True}}
]
room_no = input("Enter room number: ")
for i in rooms:
     if i['room'] == room_no:
          if i['occupant'] == None:
            print("Vacant")
          else:
            meal_cost=0
            if i['meals']['breakfast']==True:
                meal_cost+=30*30
            if i['meals']['lunch']==True:
                meal_cost+=60*30
            if i['meals']['dinner']==True:
                meal_cost+=60*30        
            bill=i['rent']+meal_cost
            print(i['room'],i['occupant'],"Bill:",bill)
          break
else:
        print("Room not found")    
