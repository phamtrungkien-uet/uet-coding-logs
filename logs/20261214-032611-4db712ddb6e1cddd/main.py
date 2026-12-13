name=input()
birth=input()
year=int(input())
birth_year=int(birth.split("-")[-1])
age=year-birth_year
if age<0:
  print("Calculated age is negative"+" "+"("+"int(age)"+")!" )
