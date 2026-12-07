# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 01:01:01 2026

@author: User
"""

n=int(input("Enter the number of students: "))

while n<1:
      print("Invalid!n must be >=1.")
      n=int(input("Enter the number of students: "))
      
names= []
tpcgrades=[]
midtermgrades=[]
finalgrades=[]

for i in range(n):
    name=input(f"Enter your name{i+1}: ")
    names.append(name)
    
    tpcgrade=float(input ("Enter your tpc grade over 100: "))
    while tpcgrade<0 or tpcgrade>100:
        print("Invalid!Grade must be between 0 and 100.")
        tpcgrade=float(input ("Enter your tpc grade over 100: "))
    tpcgrades.append(tpcgrade)
    
    midtermgrade=float(input("Enter your midterm exam grade over 100: "))
    while midtermgrade<0 or midtermgrade>100:
        print("Invalid!Grade must be between 0 and 100.")
        midtermgrade=float(input("Enter your midterm exam grade over 100: "))
    midtermgrades.append(midtermgrade)
    
    finalgrade=float(input("Enter your final exam grade over 100: "))
    while finalgrade<0 or finalgrade>100:
        print("Invalid!Grade must be between 0 and 100.")
        finalgrade=float(input("Enter your final exam grade over 100: "))
    finalgrades.append(finalgrade)
    
totalgrades=[] 

for i in range(n):
   totalgrade=(tpcgrades[i]*0.2) + (midtermgrades[i]*0.3) + (finalgrades[i]*0.5)
   totalgrades.append(totalgrade)
   
nbpassed=0
nbfailed=0
total=0
passedstudents=[]
failedstudents=[]
maximum=totalgrades[0]
minimum=totalgrades[0]
higheststudent=names[0]
loweststudent=names[0]

for i in range(n):
    total+=totalgrades[i]
    
    if totalgrades[i]>=90:
        mention="Excellent"
        
    elif totalgrades[i]>=80:
        mention="Very Good"
        
    elif totalgrades[i]>=70:
        mention="Good"
        
    elif totalgrades[i]>=60:
        mention="Pass"
        
    else:
        mention="Fail"
        
    print(f"{names[i]}: {totalgrades[i]:.2f} - {mention}")
    
    if totalgrades[i]>=60:
        nbpassed+=1
        passedstudents.append(names[i])
        
    else:
        nbfailed+=1
        failedstudents.append(names[i])
        
    if totalgrades[i]>maximum:
        maximum=totalgrades[i]
        higheststudent=names[i]
        
    if totalgrades[i]<minimum:
        minimum=totalgrades[i]
        loweststudent=names[i]
        
average=total/n   
passpercentage=(nbpassed/n)*100
failpercentage=100-passpercentage
        
print("The number of passed students is:",nbpassed,"and they are:",passedstudents)
print("The highest grade is:",maximum,"by",higheststudent)
print("The number of failed students is:",nbfailed,"and they are:",failedstudents)
print("The lowest grade is:",minimum,"by",loweststudent)
print(f"The average is:{average:.2f}")
print("The pass percentage is:",passpercentage)
print("The fail percentage is:",failpercentage)