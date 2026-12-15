# 933. Number of Recent Calls — Easy — Queue

```python
class RecentCounter:

    def __init__(self):
        self.requests = []

    def ping(self, t: int) -> int:

        self.requests.append(t)

        while self.requests[0] < t - 3000:

            self.requests.pop(0)

        return len(self.requests)
```
<img width="1871" height="906" alt="image" src="https://github.com/user-attachments/assets/224a3fec-7aa2-4980-9b9c-c7ad442269f8" />

**1. Problem in my own words:**

Given a sequence of timestamps, run a ping() function that adds each new request and returns the number of requests within the current time range of 3000 milliseconds, including the current request.

**2. Key idea / pattern:**

I initialized the class by creating an array requests which acts as a queue. Then when each ping function is called, the time stamp that isn’t included in the range will be popped from the first part of the array.

**3. Step-by-step approach:**

a. Initialize by creating an array called requests.

b. Inside the ping function append the input time into the requests.

c. While the 1st item of the request isn’t within the 3000milliseconds range pop it from the first part of the array.

d. Return the length of the array requests.

**4. Walkthrough:**

Given the input timestamps 1, 100, 3001, 3002.

- ping(1): Add 1. No requests are outside the time range. Return 1.
- ping(100): Add 100. Both requests are within the range. Return 2.
- ping(3001): Add 3001. All three requests are within the range. Return 3.
- ping(3002): Add 3002. The allowed range is [2, 3002], so timestamp 1 is removed. Return 3.

**5. Complexity:**

The time complexity is O(n) because we just appended time stamps and iterated through a while loop only once. The space complexity is O(n) since we used requests to store the results.

**6. Edge cases:**

When several requests with identical time stamps are used as an input, they are all accepted as they are within the set time frame. When the request is older than 3000 milliseconds, the while loop removes it from the beginning of the list.

**7. Attempts and mistakes:**

Initially, I needed to understand how classes and objects work, particularly the purpose of __init__ and self. After understanding the basic concept of classes and objects, I was able to implement it on my code using queue.
