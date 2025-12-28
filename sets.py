print("Sets are also defined in curly brackets but not in key+value format. There is a slight difference between dictionary and set")
print("A set stores unique values (no duplicates).Order is not fixed. You can add items using .add")

# | will prevent the repetition of numbers or words
set1={1, 2, 3, 4, 5}
set2 = {5, 6, 7, 8, 9, 10}
result= set1 | set2
print(result)



seta={"apple " "banana ""peach"}
setb={"banana " "orange " "grapes"}
result=seta | setb
print(result)

#  ^ this will remove duplicates
set3 = {1, 2, 3}
set4={3, 4, 5}
result=set3^set4
print(result)