**841. Keys and Rooms — Medium — Graph / DFS**

```python
class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        stack = [0]
        visited = set()
        visited.add(0)
        while stack:
            curr = stack.pop()
            for i in rooms[curr]:
                if i not in visited:
                    visited.add(i)
                    stack.append(i)
        if len(visited)==len(rooms):
            return True
        else:
            return False
```

<img width="1886" height="920" alt="image" src="https://github.com/user-attachments/assets/32c3c403-48f2-4003-b9d1-df8f00be65c4" />


**1. Problem in my own words:**

Given an array of rooms where each room has keys to other rooms decide if all rooms can be entered assuming that initially only room 0 is open.

**2. Key idea/pattern:**

I implemented a depth-first search to explore rooms using keys. A stack was used to hold rooms requiring further exploration and a set was used to record which rooms had been discovered. The set helped to prevent revisiting rooms. To decide if all rooms could be entered I then checked whether the number of rooms in the set matched the total number of rooms.

**3. Step-by-step approach:**

1. Construct a stack and add room 0 to it (as this is the only initially open room).

2. Construct a set and add 0 to it.

3. If there are still elements in the stack perform the following steps:

4. Remove and save the final element of the stack as variable ‘curr’.

5. For each key in rooms[curr] do the following:

6. If the key is not in the set then add it to both the set and stack.

7. Continue until the stack is empty.

8. If the size of the set matches the number of rooms then return True.

9. Otherwise, return False.

**4. Walkthrough:**

For rooms = [[1,2],[3],[],[]], initially the stack is [0] and the set contains 0. We then remove 0 from the stack and look at the keys in rooms[0] – keys 1 and 2. As these are not in the set they are added to both the set and stack. The stack is now [1,2]. Next we remove 2 from the stack – however, room 2 does not have any keys so nothing is added. Then we remove 1 from the stack and add key 3 (from rooms[1]) to both the stack and set. Lastly, we remove 3 from the stack. Again, room 3 does not have any keys and so the stack is emptied and the while loop stops. The set now contains all four room numbers: 0, 1, 2 and 3. As the size of the set is equal to the number of rooms our program returns True.

**5.Complexity:**

As mentioned above, the time complexity is O(n+k) where n is the number of rooms and k is the number of keys across all rooms. Each enterable room is examined once and its keys are also analysed. The space complexity is O(n) as both a stack and set may store up to n room numbers**.**

**6. Edge Cases:**

If room 0 does not have any keys then after the first iteration of the while loop the stack will be empty and our program will return False as the remaining rooms cannot be entered. Should more than one room contain keys to the same room then our set ensures that a particular room is not added to the stack more than once. Furthermore, if some rooms cannot be entered then the size of the set will not match the number of rooms and our program will return False.

**7. Attempts and Mistakes:**

I struggled to work out how to recognise which rooms had already been entered. I recognised that using just a stack could result in re-examining rooms particularly where rooms have keys to each other. To overcome this problem I used a set to record which rooms had been discovered and checked whether a room was already in the set prior to adding it to the stack.
