'''<p>Add a 'meals' dictionary inside each room's dictionary in 'pg_room_register.py', with the 
keys 'breakfast', 'lunch' and 'dinner' set to True or False. Then print a monthly bill line for 
every occupied room: the rent plus ₹30 a day for breakfast, ₹60 for lunch and ₹60 for dinner, for
a 30-day month. Hint: `rooms['R101']['meals']['lunch']` reads three levels deep.</p>'''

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

for i in rooms:
    if i['occupant']!=None:
        meal_cost=0
        if i['meals']['breakfast']==True:
            meal_cost+=30*30
        if i['meals']['lunch']==True:
            meal_cost+=60*30
        if i['meals']['dinner']==True:
            meal_cost+=60*30        
        bill=i['rent']+meal_cost
        print(i['room'],i['occupant'],"Bill:",bill)