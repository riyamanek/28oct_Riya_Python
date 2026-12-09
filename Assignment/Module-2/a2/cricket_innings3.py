'''<p>Add a list `cumulative` to 'cricket_innings.py' that holds the running total after each over,
 built with a loop over `range(len(overs))` and `append()`. Print each over's running total next to
   its runs. Hint: For index `i` above 0, the running total is `cumulative[i - 1] + overs[i]`; 
   the first over is just `overs[0]`.</p>
'''
overs=[7,12,8,18,10,5,9,6,14,18,
      11,4,20,19,21,15,8,5,18,11]

cumulative=[]

for i in range(len(overs)):
    if i==0:
        total=overs[0]
    else:
        total=cumulative[i - 1] + overs[i]
    cumulative.append(total)

    print("Over",i+1,"Run:-",overs[i],"|| Running total:-",cumulative[i])            


