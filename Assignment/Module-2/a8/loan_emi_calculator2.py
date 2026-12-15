'''<p>Change `monthly_emi` in 'loan_emi_calculator.py' so that `annual_rate` defaults to 10.5 and 
`years` defaults to 3. Then print the EMI for three calls: only ₹2,00,000 as the principal;
 ₹2,00,000 with `years=7`; and all three values as keywords in the order `years=2, principal=250000,
 annual_rate=8`. Hint: Parameters with default values must come after those without, and a 
 positional argument cannot follow a keyword argument in a call.</p>
'''

def monthly_emi(principal,annual_rate=10.5,years=3):
    r=annual_rate/12/100
    n=years*12
    emi=principal*r*(1+r)**n/((1+r)**n-1)
    return emi
x=monthly_emi(200000)
print("Monthly EMI: ₹",round(x,2))

y=monthly_emi(200000,years=7)
print("Monthly EMI: ₹",round(y,2))

z=monthly_emi(years=2,principal=250000,annual_rate=8)
print("Monthly EMI: ₹",round(z,2))