"""
1. A function that:
Takes a list of numbers
Returns the average

2. A dictionary that stores:
name
age
skills (as a list)

3. A loop that prints:
"Skill: <skill>" for each skill
"""

numbers = [1, 2, 3, 4, 5] 
def average(nums): 
    if not nums:
        return 0
    return sum(nums) / len(nums) 

print("Average:", average(numbers)) 

user = { "name" : "Arbie", "age" : 36, "skills" : ["Python", "JavaScript", "SQL"] } 

for skill in user["skills"]: 
    print(f"Skill: {skill}")

    
"""
✅ CHECKPOINT (Youre Ready to Move On If…)

You can:

Explain the difference between a list and a dict
    A list is an ordered collection of items that can be accessed by their index, while a dictionary is an unordered collection of key-value pairs that can be accessed by their keys.

Write a function without Googling

Read Python code and understand it

✅ You passed Phase 1  Day 1
Your Python foundation is solid enough to move forward.
"""