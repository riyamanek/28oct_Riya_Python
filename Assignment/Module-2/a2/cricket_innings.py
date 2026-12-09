'''<p>Create a file named 'cricket_innings.py' with a list `overs` holding the runs scored in each
 of 20 overs by a fictional team, 'Sabarmati Strikers', with every value between 0 and 22. 
 Use a for loop directly on the list to calculate and print the total score and the number of 
 overs in which 10 or more runs were scored.</p>
'''

overs=[7,12,8,18,10,5,9,6,14,18,
      11,4,20,19,21,15,8,5,18,11]

total=0
count=0

for runs in overs:
    total=total+runs
    if runs >= 10:
        count=count+1

print("Sabarmati Strikers")
print("Total Score:-",total)
print("overs in 10 or more runs:-",count)            

