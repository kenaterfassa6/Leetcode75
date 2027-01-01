**17. Letter Combinations of a Phone Number — Medium — Backtracking**

```python
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        res = []
        def bt(path,idx):
            if idx== len(digits):
                res.append(path)
                return
            for i in phone[digits[idx]]:
                bt(path+i,idx+1)
        bt("",0)
        return res
```

<img width="1902" height="914" alt="image" src="https://github.com/user-attachments/assets/7115c680-564d-4cd9-a5b2-9e9249d243e5" />


**1. Problem in my own words:**

Given a string of digits (from 2 to 9), produce all possible letter combinations corresponding to these digits (as found on a telephone keypad). The order of the produced combinations does not matter.

**2. Key idea/pattern:**

I used a backtracking approach and produced a ‘phone’ dictionary to associate digits with their respective letters. A function called ‘bt’ was then produced – it accepts both a ‘path’ (representing a combination of letters so far) and an ‘idx’ (representing the index of the current digit).

For each digit, I looped through its letters and recursively added these letters to ‘path’ whilst incrementing ‘idx’. When ‘idx’ reaches the same value as the length of ‘digits’, the combination represented by ‘path’ is added to a list called ‘res’. As strings are immutable, there is no requirement to re-define ‘path’.

**3. Step-by-step approach:**

1. Construct a ‘phone’ dictionary associating digits with their letters.
2. Create an empty list called ‘res’.
3. Define a function ‘bt’ which accepts ‘path’ and ‘idx’ as arguments.
4. If ‘idx’ is the same as the length of ‘digits’, add ‘path’ to ‘res’ and return from ‘bt’.
5. Otherwise, loop through the letters associated with digits[idx] (from ‘phone’).
6. Recursively call ‘bt’ with arguments (path+i, idx+1) for each letter ‘i’ in the above loop.
7. Finally, call ‘bt’ with arguments (“”, 0) and return ‘res’.

**4. Walkthrough:**

For digits = “23” (2 → ‘abc’, 3 → ‘def’):

| **path** | **idx** | **Action**            |
| -------- | ------- | --------------------- |
| ""       | 0       | Iterate through "abc" |
| "a"      | 1       | Iterate through "def" |
| "ad"     | 2       | Append "ad" to res    |
| "ae"     | 2       | Append "ae" to res    |
| "af"     | 2       | Append "af" to res    |
| "b"      | 1       | Iterate through "def" |
| "bd"     | 2       | Append "bd" to res    |
| "be"     | 2       | Append "be" to res    |
| "bf"     | 2       | Append "bf" to res    |
| "c"      | 1       | Iterate through "def" |
| "cd"     | 2       | Append "cd" to res    |
| "ce"     | 2       | Append "ce" to res    |
| "cf"     | 2       | Append "cf" to res    |

Result = ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]

**5. Complexity:**

Time complexity is O(n×4n) where n is the length of ‘digits’. There are up to 4n combinations (as each digit has up to 4 letters) and each of these combinations has length n.

Excluding ‘res’, the space complexity is O(n²) as strings of increasing length are stored as the backtracking function progresses. Including ‘res’, space complexity is O(n×4n).

**6. Edge Cases:**

For a single digit, each of its associated letters is returned. For digits 7 and 9, all 4 of their associated letters are considered in the for loop. Each digit is analysed separately even if they are the same. An extra condition is required in order to return an empty list if an empty string is allowed.

**7. Attempts and mistakes:**

At first I did not know how to produce all letter combinations (without using several nested loops). However, I realised that backtracking could be used to select letters (recursively) until a full combination is produced. As ‘path’ produces a new string, there is no requirement to re-define ‘path’.
