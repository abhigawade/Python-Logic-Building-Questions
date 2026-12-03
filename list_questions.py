
# List Questions
# Interchange first and last elements in a list

li_one = [1,4,7,3,9,4,2]

li_one[0], li_one[-1] = li_one[-1], li_one[0]

print(li_one)

# Find Largest element in List
li_one = [1,4,3,7,5,8,2]
max_ele = li_one[0]
for i in li_one:
    if i > max_ele:
        max_ele = i
        
print(max_ele)

# Find smallest element in List
li_one = [1,4,3,7,5,8,2]
min_ele = li_one[0]
for i in li_one:
    if i < min_ele:
        min_ele = i
        
print(min_ele)

#Sum of Number Digits in List in Python
li_one = [123, 456, 789]
li_two = []
for i in li_one:
    tot = 0
    while i > 0:
        dig = i % 10
        tot = tot + dig
        i = i // 10
    li_two.append(tot)
print(li_two)

#Remove Duplicates from a List in Python
li_one = [1,3,2,4,5,6,3,1,7,5,9]
li_two = []
for i in li_one:
    if i not in li_two:
        li_two.append(i)
        
print(li_two)

# Find second largest element in list
li_one = [1, 2, 4, 8, 5, 4]

max_ele = float('-inf')
sec_max = float('-inf')

for i in li_one:
    if i > max_ele:
        sec_max = max_ele
        max_ele = i
    elif i > sec_max and i != max_ele:
        sec_max = i

print(sec_max)

# Reverse a List k times
li_one = [1,2,3,4,5]   #[4,5,1,2,3]
k =  2
for i in range(1, k+1):
    val = li_one.pop()
    li_one.insert(0,val)
    
print(li_one)

#Merge Two Lists
li_one = [1,2,3]
li_two = [4,5,6]

for i in li_two:
    li_one.append(i)
    
print(li_one)

# Method two
li_one.extend(li_two)
print(li_one)

# Move all zeros to end
li_one = [1,4,7,0,3,0,2,5,0,6]
n = len(li_one)
for i in range(0,n):
    if li_one[i] == 0:
        val = li_one.pop(i)
        li_one.append(val)
        
print(li_one)

# Reverse a List using while loop
li_one = [1,2,3,4,5,6]
li_two = []
i = len(li_one)-1
while(i>=0):
    li_two.append(li_one[i])
    i -= 1
    
print(li_two)

# Two Sum Problem
li_one = [0,1,2,3,5,6,7,8,9,11,14]
target = 9
res_list = []
left = 0
right = len(li_one)-1

while(left<right):
    ele_sum = li_one[left] + li_one[right]
    if ele_sum == target:
        res_list.append((li_one[left], li_one[right]))
        left += 1
        right -= 1
    elif ele_sum > target:
        right -= 1
    else:
        left += 1
        
print(res_list)


# Rotate a List by one place

li_one = [1,2,3,6,8,9]
res_list = [9,1,2,3,6,8]

last_ele = li_one.pop()
li_one.insert(0, last_ele)
print('Result List -- ',li_one)


# Merge two sorted list and remove duplicate
li_one = [1,2,3,4]
li_two = [2,4,5,7]

res_li = []

for num in li_one + li_two:
  if num not in res_li:
    res_li.append(num)

print(sorted(res_li))
