'''<p>Finish 'cricket_innings.py' by printing the over number in which the running total first 
reached 50, 100 and 150, or 'not reached' when it never did. Run the program for your 20-over list
 and for a second list of only 8 overs, so that it works with any list length. Paste both outputs
   as a comment at the end of the file. Hint: Use `len(overs)` instead of the number 20.</p>'''

overs=[7,12,8,18,10,5,9,6,14,18,
      11,4,20,19,21,15,8,5,18,11]

cumulative=[]

for i in range(len(overs)):
    if i==0:
        total=overs[0]
    else:
         total=cumulative[i - 1] + overs[i]
    cumulative.append(total)

fifty="Not reached"
hundred="Not reached"
one_fifty="Not reached"

for i in range(len(overs)):
    if cumulative[i]>=50 and fifty=="Not reached":
        fifty=i+1
    if cumulative[i]>=100 and hundred=="Not reached":
        hundred=i+1
    if cumulative[i]>=150 and one_fifty=="Not reached":
        one_fifty=i+1
print("50 run reached:-",fifty)
print("100 run reached:-",hundred)
print("150 run reached:-",one_fifty)        