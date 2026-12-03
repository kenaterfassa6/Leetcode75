# 151. Reverse Words in a String — Medium — Array / String
```python
class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        result = ""

        for i in range(len(words)-1,-1,-1):
            result += words[i]
            if i != 0:
                result += " "

        return result
```
<img width="1879" height="916" alt="image" src="https://github.com/user-attachments/assets/c837ac6c-9ea1-4f06-8eda-ee8d6e7a2a7c" />

## 1. Problem in my own words

Given a string reverse the order of the words after trimming out leading and trailing empty spaces.

## 2. Key idea / pattern

Use the split method to get the list of words in the string. Iterate through the list starting from the end and store each word on the result. If the index isn't 0 make sure to add a space. Return result.

## 3. Step-by-step approach

a. Create a words list that stores the words in the string s by trimming the space found around the words.

b. Create a result variable which stores the reversed words.

c. Iterate through the words list starting from the end and add space when the index is different from zero.

d. Return result.

## 4. Walkthrough

Given the string = " hello world ", our words list stores ["hello","world"] after trimming the space around those words. Then we iterate through the words list from the end and add them to result. The first iteration adds world to the result followed by a space. The second iteration adds the word result. Finally our program returns "world hello".

## 5. Complexity

The Time Complexity becomes O(n²) since we are concatenating new characters to the result string. The Space Complexity becomes O(n) because we store the words in a list and build a new result string.

## 6. Edge cases

The edge cases are when we have leading and trailing spaces, multiple spaces between words, a single word and an empty or whitespace-only string.

## 7. Attempts and mistakes

Originally I mistakenly used split(" ") which kept empty strings. I then changed to just using split(). I also put the parameters for range() incorrectly into the list index brackets. I then changed my code so that the loop ran from the last word to the first by having range(len(words)-1, -1, -1).
