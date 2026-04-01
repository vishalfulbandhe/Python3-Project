import numpy as np 

result = np.array([40,65,78,90,85,75,60,50,45,70])

# Grade function
def calculate_grade(marks):
  if marks >= 85 :
    return "Distinction"

  elif marks >= 75 :
    return "First Class"

  elif marks >= 40 :
    return "Second Class"

  else:
    return "Fail"    
  
print("============ Student Result Analyzer ================")  

# For Class Anlysis
print("Class Analysis ----->>>>> ")    

print("Highet Marks:",np.max(result))
print("Lowest Marks:",np.min(result))
print("Mean Marks:",round(np.mean(result),2))
print("Median Marks:",np.median(result))
print("Standard Deviation:",round(np.std(result),2))

# Class Grade Report 
print("\n --- Class Grade Report -->>> ")

distinction = (result >= 85).sum()
first_class = ((result >= 75) & (result < 85)).sum()
second_class = ((result >= 40) & (result < 75)).sum()
fail = (result < 40).sum()

for marks in result:
  grade = calculate_grade(marks)

  if grade == "Distinction":
    distinction += 1

  elif grade == "First_class":
    first_class += 1

  elif grade == "Second_class":
    second_class += 1

  else:
    fail += 1


# For Greade Distribution 
print("\n --Grade Distribution --->>> ")

print("Distinction:",distinction)
print("First Class:",first_class)
print("Second Class:",second_class)
print("Fail:",fail)
    
# Finally Student Result 

print("\n---Student Result -->>>")
student = int(input("Enter your marks:"))
print("Your Grade:",calculate_grade(student))




