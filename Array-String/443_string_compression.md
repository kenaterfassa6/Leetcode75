# 443. String Compression — Medium — Two Pointers / Array

```python
class Solution:
    def compress(self, chars: list[str]) -> int:
        count = 1
        idx = 0

        for i in range(1, len(chars)):
            if chars[i] == chars[i-1]:
                count += 1
            else:
                if count != 1:
                    for digit in str(count):
                        idx += 1
                        chars[idx] = digit

                idx += 1
                chars[idx] = chars[i]
                count = 1

        # for the last index
        if count != 1:
            for digit in str(count):
                idx += 1
                chars[idx] = digit

        return idx + 1
```

<img width="1871" height="921" alt="image" src="https://github.com/user-attachments/assets/87821109-8944-4da9-9072-ede05d8b70f7" />

**1. Problem in my own words:**

Given a list of characters, return the length of the compressed version, the compressed version being the list modified in a way where a character and its count in the list are put side by side.

**2. Key idea / pattern:**

I used a two pointer approach one being the reading pointer i, found in the for loop and a writing pointer idx that tracks where we should replace the count in the list nums.

**3. Step-by-step approach:**

a. Set count to 1 and idx to 0 initially.

b. Iterate through nums using a for loop starting from index 1.

c. If nums[i]==nums[i-1] increase count by 1.

d. If nums[i]!=nums[i-1] and count != 1 iterate through the digits of count and increase idx by 1.

e. After exiting the 2nd loop increase idx by 1, set num[idx] to num[i] and reset count to 1.

f. Finally for the last index if count != 1, iterate through the digits of count and increase idx by 1.

g. Return idx + 1

**4. Walkthrough:**

Given the list ["a","a","b","b","b"]. Initially, a count value of 1 and index value of 0 are set. Since index 0 contains "a" we begin our loop from index 1. As the character at index 1 is identical to that at index 0, count is increased to 2. Next, we come across a character value of "b" at index 2. This is different to the preceding character. So, we add the value of count (currently 2) to index 1. We then increase our index and add "b" to the current index. Count is then set back to 1. There are two subsequent "b" values and so count is raised to 3. After the loop, we add 3 to index 3. Our list now looks : ["a", "2", "b", "3", "b"]. Finally, we return the value idx+1 i.e. 4.

**5. Complexity:**

This has O(n) time complexity as we need to loop through the characters of the list and string. The Space Complexity is O(1) because we changed the given list in place and only used two variables idx and count.

**6. Edge cases:**

The edge cases are a list containing only one character, characters that don't repeat consecutively, when all characters are the same, counts with multiple digits (e.g. 12) and an empty list.

**7. Attempts and mistakes:**

I initially tried to use a separate output list but I then realized that the problem wanted me to modify the list in place. I then came up with the idea of count and index which turned out to be an efficient way to solve the problem.
