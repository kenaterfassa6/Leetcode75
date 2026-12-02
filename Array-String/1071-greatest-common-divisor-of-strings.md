# 1071. Greatest Common Divisor of Strings — Easy — Array / String

---

## Accepted Code

```python
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        def gcd(num1,num2):
            gcd = []
            i = 1
            while i<=num1 and i<=num2:
                if num1%i==0 and num2%i==0:
                    gcd.append(i)
                i+=1
            return gcd[-1]
        idx = gcd(len(str1),len(str2))
        store = str1[0:idx]
        for i in range(0,len(str1),idx):
            if store == str1[i:i+idx]:
                continue
            else:
                return ""
        for j in range(0,len(str2),idx):
             if store == str2[j:j+idx]:
                continue
             else:
                return ""
        return store
```

---

## Proof of Acceptance

<img width="975" height="470" alt="image" src="https://github.com/user-attachments/assets/5149061e-e6ee-4e83-97a1-018c8ff78c6f" />

---

## 1. Problem in my own words

Given two strings string1 and string2 return a result that divides both the strings.

## 2. Key idea / pattern

I first calculate the GCD of the 2 strings. This gives me the longest potential length of a repeated pattern. I then extract this section of str1 and analyse if it is regularly repeated within both strings. If so, I output that segment. Otherwise, I output an empty string.

## 3. Step-by-step approach

1. Create a ‘gcd’ method that calculates the greatest common divisor of 2 numbers. This is the largest number that can be used to divide both of the numbers with no remainder.
2. Calculate the GCD of the lengths of both strings.
3. The GCD will be the maximum length of a common repeated substring.
4. Obtain the substring to be checked by taking the first ‘idx’ characters of str1 (str1[0:idx]).
5. Step along str1 in increments of ‘idx’ and compare each section with the substring.
6. Should there be a section that does not match the substring, return an empty string.
7. Perform the above check on str2 also.
8. If both strings successfully complete the check then return the substring. Return result

## 4. Walkthrough

Let string 1 (str1) equal "ABCABC". String 1 has a length of 6 and string 2 (str2) has a length of 3. The gcd() function determines the greatest common divisor of these values to be 3. This is then placed into variable idx so that we can take the initial section of string 1 of length 3; "ABC". The first loop then compares string 1 against multiple substrings of length 3 to establish if string 1 is made up of a series of "ABC"s. This is successful. Then, the second loop does the identical comparison for string 2. Again, this is successful. As both strings can be constructed from the potential repeated section, "ABC" is outputted.

## 5. Complexity

Where n is the length of string 1 and m is the length of string 2.

**Time Complexity: O(n + m)**

The Time Complexity of the GCD function is O(min(n,m)), and the two whilst loops add another O(n + m).

**Space Complexity: O(min(n,m))**

Apart from the extra space needed for the sub-string, the GCD function also needs to store the common divisors in an array.

## 6. Edge cases

Important edge cases are matching strings e.g. both being "ABC", meaning that the whole string can act as the common sub-string. Additionally, a longer string such as "ABCABC", can share a common sub-string with a shorter string such as "ABC". When two strings do not share a common re-occurring pattern (e.g. "LEET" and "CODE") then the function will return an empty string as there is no common sub-string. Validation loops also recognise if one string does not comprise of repeated instances of the sub-string and so will return an empty string.

## 7. Attempts and mistakes

I first used a dictionary to count how many times each character appears in str1. I then checked if these characters also appeared in str2. My method was unsuccessful however as it does not account for the sequence and reoccurrence of characters. If, for example, the most frequently occurring sub-string was ‘aa’, a dictionary would register that there are 2 a’s. It therefore does not recognise that there is a sub-string of 2 a’s. Thus, although my method was able to recognise which characters were common between the two strings, it was not effective at ascertaining the longest common re-occurring sub-string.
