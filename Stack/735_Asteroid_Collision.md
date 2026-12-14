**735. Asteroid Collision — Medium — Stack**

```python
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        for a in range(len(asteroids)):
            while asteroids[a] < 0 and stack and stack[-1] > 0:
                if abs(asteroids[a]) > abs(stack[-1]):
                    stack.pop()
                elif abs(asteroids[a]) < abs(stack[-1]):
                    break
                else:
                    stack.pop()
                    break
            else:
                stack.append(asteroids[a])

        return stack
```
<img width="1894" height="919" alt="image" src="https://github.com/user-attachments/assets/0f4ddb07-e270-4db2-8248-1c8c3e530b82" />

**1. Problem in my own words:**

Given an array asteroids of integers representing asteroids in a row, find out the state of the asteroids after all collisions.

**2. Key idea / pattern:**

I used a stack because it helps me track the asteroids that survived and checks whether the incoming asteroid collides or survives collision.

**3. Step-by-step approach:**

a. Create a stack.

b. Iterate through the given asteroids.

c. Check whether the current asteroid is moving left (negative) and the top of the stack is moving right (positive). If both conditions are true, they are moving toward each other and may collide.

d. Compare them in absolute values and if the current asteroid is larger, pop the top asteroid and continue checking for more collisions.

e. If the current asteroid is smaller, break because the current asteroid is destroyed.

f. If they are equal, pop the top asteroid and break because both are destroyed.

g. If no collision occurs simply append it to the stack.

h. Return the stack.

**4. Walkthrough:**

**Input:** asteroids = [5, 10, -5]

- Initially, the stack is empty.
- First asteroid: 5. It is moving right, so append it to the stack. Stack = [5].
- Second asteroid: 10. It is also moving right, so append it. Stack = [5, 10].
- Third asteroid: -5. It is moving left, and the top of the stack is 10, moving right. A collision occurs.
- Compare their absolute values: |-5| = 5 and |10| = 10.
- Since 5 is smaller than 10, the current asteroid -5 is destroyed.

**Final stack:** [5, 10]

**5. Complexity:**

The time complexity is O(n) because we used a stack and appending and popping to a stack has a linear time. The space complexity is O(n) since we used a stack to store the asteroids.

**6. Edge cases:**

In the case of an empty input my program returns an empty list. When different-sized asteroids are moving toward each other, the smaller asteroid is destroyed. Zero does not collide under the code's conditions and is preserved.

**7. Attempts and mistakes:**

I initially struggled to break out of the entire loop because the break function stops the while loop only. The else attached to the while loop helped me append the current asteroid only when the loop finishes without encountering a break.
