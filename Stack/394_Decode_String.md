
# 394. Decode String — Medium — Stack

```python
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        for i in range(len(s)):
            if s[i] != "]":
                stack.append(s[i])
            else:
                word = ""
                while stack[-1] != "[":
                    word = stack.pop() + word

                stack.pop()

                num = ""
                while stack and stack[-1].isdigit():
                    num = stack.pop() + num

                stack.append(int(num) * word)

        return "".join(stack)
```

<img width="1882" height="913" alt="image" src="https://github.com/user-attachments/assets/01574661-967c-4dbd-b637-cc5f1f82018b" />

## 1. Problem in my own words:

Given an encoded string, return its decoded string according to the rule where the encoded string inside the square brackets is being repeated exactly k times where k is the number before the bracket.

## 2. Key idea / pattern:

I used a stack to store each character inside the string and set condition when the current character is a closing bracket ("]"). The condition is to store the string before the bracket till it encounters an opening bracket and then appending the string into the stack. After going through the process I returned the joined version of the stack.

## 3. Step-by-step approach:

a. Create a stack.

b. Iterate through s using for loop by range.

c. If the current iteration isn’t a closing bracket append it to the stack.

d. If it is an opening bracket, add the last elements of the stack until an opening bracket appears into word.

e. Pop the stack again to remove the opening bracket.

f. Store the number before the bracket in num.

g. Append int(num)*word into the stack.

h. Return the joined stack.

## 4. Walkthrough:

Given s = "3[a2[c]]"

Read 3: Store the repetition number.

Read [: Push ("", 3) onto the stack and start a new string.

Read a: Add it to the current string.

Read 2: Store the new repetition number.

Read [: Push ("a", 2) onto the stack and start a new string.

Read c: Add it to the current string.

Read ]: Pop ("a", 2) and combine "a" + "c" * 2, resulting in "acc".

Read ]: Pop ("", 3) and combine "" + "acc" * 3, resulting in "accaccacc".

Final output: "accaccacc"

## 5. Complexity:

The time complexity is O(n) because the algorithm iterates through the input string once. The space complexity is O(n) because the stack stores previous strings and repetition numbers, which can grow with the input size.

## 6. Edge cases:

When the input is a single character the program returns it as it is if it’s a letter. When multiple-digit repetition numbers come before the bracket the program builds the complete number digit by digit.

## 7. Attempts and mistakes:

I initially attempted the problem using recursion but it wasn’t efficient. So I resorted to using a stack which is both time and space efficient.
