#Checked balance parameters 

s = "({[]})"
stack = []

pairs = {')': '(', '}': '{', ']': '['}

valid = True

for char in s:
    if char in "({[":
        stack.append(char)
    else:
        if not stack or stack.pop() != pairs[char]:
            valid = False
            break

print(valid)
