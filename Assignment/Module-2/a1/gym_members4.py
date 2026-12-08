'''<p>Finish 'gym_members.py' with a while-loop menu (1 Show all, 2 Update fee by name, 
3 Remove by name, 4 Exit). Test by updating a member's fee to ₹1,800, removing one member, 
and removing the unknown name 'Zoya', which must print 'Member not found'. Paste the outputs as
 a comment at the end of the file. Hint: Loop with `range(len(members))` to find the record whose 
 name matches.</p>'''

listmember=[
    ['Riya',20,'Ahmedabad',2000,True],
    ['Priya',21,'Ahmedabad',1500,True],
    ['Maira',18,'Rajkot',1000,False],
    ['Diya', 22, "Ahmedabad", 1300, True],
    ['Nisha', 28, "Ahmedabad", 1700, True],
    ['Kabir',24,'Rajkot',1500,True]
]
while True:
    print("1 Show All")
    print("2 Update fee by name")
    print("3 Remove by name")
    print("4 Exit")

    choice =input("enter your choice")

    if choice=="1":
        for i in range(len(listmember)):
            print(listmember[i])
    elif choice=="2":
        name=input("enter your name:-")
        for i in range(len(listmember)):
            if listmember[i][0]==name:
                listmember[i][3]=1800
                print("Fee Update Successfully")
                break
        else:
            print("Member Not found")
    elif choice=="3":
        name=input("enter your name:-")
        for i in range(len(listmember)):
            if listmember[i][0]==name:
                removed=listmember.pop(i)
                print("Removed:-",removed)
                break
        else:
            print("Member not found")
    elif choice=="4":
        print("Exit")
        break
    else:
        print("invalid choice")

