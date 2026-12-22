# 649. Dota2 Senate — Medium — Queue

```python
from collections import deque

class Solution:
    def predictPartyVictory(self, senate: str) -> str:

        radiant = deque()

        dire = deque()

        n = len(senate)

        for i in range(n):

            if senate[i] == "R":

                radiant.append(i)

            else:

                dire.append(i)

        while radiant and dire:

            r = radiant.popleft()

            d = dire.popleft()

            if r < d:

                radiant.append(r + n)

            else:

                dire.append(d + n)

        if radiant:

            return "Radiant"

        else:

            return "Dire"
```

![Uploading image.png…]()


## 1. Problem in my own words:

Given a string with two parties radiant and dire, return the winning party. The rule of the game is each senator gets to ban the senator in the opposite party turn by turn. The game goes on until only one party is left.

## 2. Key idea / pattern:

I used two queues to store the indices of the senators. The queue with the lowest index gets the turn to ban since it represents the senator that appears early in our string. We add a senator’s index plus n when the senator uses their turn and survives.

## 3. Step-by-step approach:

a. Set up two empty queues radiant and dire to store their respective indices.

b. Set up the variable n that represents the length of the string senate.

c. Iterate through the string using range and store the indices in their respective queues.

d. Set up a while loop that runs in the condition that the two queues aren’t empty.

e. Store the popped value for both queues in two variables r and d.

f. If r<d, append the added index r+n in the radiant queue, otherwise, append d+n in the dire queue.

g. Return the non-empty queue after exiting the loop.

## 4. Walkthrough:

Given senate = "RDD"

n = 3

**Initial deques:**

- radiant = deque([0])
- dire = deque([1, 2])

**First round:**

- r = radiant.popleft() → r = 0
- d = dire.popleft() → d = 1
- 0 < 1 → True, so Radiant bans Dire.
- radiant.append(0 + 3) → radiant = deque([3])

**After first round:**

- radiant = deque([3])
- dire = deque([2])

**Second round:**

- r = radiant.popleft() → r = 3
- d = dire.popleft() → d = 2
- 3 < 2 → False, so Dire bans Radiant.
- dire.append(2 + 3) → dire = deque([5])

**Final deques:**

- radiant = deque([])
- dire = deque([5])

The while loop stops because Radiant is empty.

Output: "Dire"

## 5. Complexity:

The time complexity of this program is O(n) because each senator is added to their respective queue with O(n) time and additionally the popleft procedure in our while loop runs at most n-1 times which makes our overall time complexity O(n). The space complexity is O(n) since we used deques to store the indices of the senators.

## 6. Edge cases:

In the case of only radiant senators, since the Dire deque is empty from the beginning, the while loop does not run which makes our program return "Radiant". In the case of only dire senators, since the Radiant deque is empty from the beginning, the while loop does not run which makes our program return "Dire".

## 7. Attempts and mistakes:

I originally used pop(0) to remove the 1st element in my queue but I realized that it would take O(n) time since it also required shifting elements. To make my program more efficient, I imported deque and used a normal queue with popleft since it improved the time complexity of removing an element to O(1).
