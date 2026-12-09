'''<p>Extend 'cricket_innings.py' to loop with `range(len(overs))` and print 'Over N: runs'
 for every over, with N starting at 1. Then print the over number with the highest runs and 
 the over number with the lowest runs; for a tie, report the first one. Constraint: Do not use
   `max()`, `min()`, `sum()` or `enumerate()`; use a loop and indexing.</p>
'''

overs=[7,12,8,18,10,5,9,6,14,18,
      11,4,20,19,21,15,8,5,18,11]

highest=overs[0]
lowest=overs[0]

highest_over=1
lowest_over=1

for i in range(len(overs)):
    print("Over",i+1,":-",overs[i])

    if overs[i]>highest:
        highest=overs[i]
        highest_over=i+1
    if overs[i]<lowest:
        lowest=overs[i]
        lowest_over=i+1

print("Highest Run:-",highest)
print("Highest Over:-",highest_over)
print("Lowest Run:-",lowest)
print("Lowest Over:-",lowest_over)            