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
