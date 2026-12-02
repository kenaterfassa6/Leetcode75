# 345. Reverse Vowels of a String — Easy — Array / String

```python
class Solution:

    def reverseVowels(self, s: str) -> str:

        lst = []

        for i in s:

            if i.lower() in "aeiou":

                lst.append(i)

        lst.reverse()

        idx = 0

        newstr = ""

        for i in range(len(s)):

            if s[i].lower() in "aeiou":

                newstr += lst[idx]

                idx += 1

            else:

                newstr += s[i]

        return newstr
```
<img width="1859" height="906" alt="image" src="https://github.com/user-attachments/assets/fd1d103d-27be-437d-8c52-b4a53c11d692" />

## 1. Problem in my own words

Given a string return the string with the vowels reversed.

## 2. Key idea / pattern

I created a list that stores the vowels in the string then I reversed the list to embed the reversed letters in place of the original vowels.

## 3. Step-by-step approach

a. Create an empty list to store the vowels in the string

b. Reverse the list

c. Create a variable idx that goes through the list one by one

d. Create another variable newstr to store the new updated string

e. Use a for loop to iterate through s and store the consonants with no further condition. Add the vowels in the order they are in the reversed list.

f. Return newstr

## 4. Walkthrough

Given the string 'hello’, the vowels ‘e’ and ‘o’ are added to a list. The list is reversed and becomes ['o', 'e']. Then the loop goes through the string one character at a time. If a vowel is found it is replaced by a vowel in the reversed list. All consonants are simply added to the newstr. The output is therefore 'holle’.

## 5. Complexity

Time Complexity is O(n) because of a single loop and a reversal. The Space Complexity is O(n) since an extra space is needed.

## 6. Edge cases

The edge cases are when no vowels are present ,when there is just one vowel, when all characters be vowels and when the string contains upper case vowels.

## 7. Attempts and mistakes

I incorrectly used lowerCase() rather than lower().
