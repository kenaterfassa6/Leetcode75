**399. Evaluate Division — Medium — Graph / DFS**

```python
class Solution:
    def calcEquation(self, equations: list[list[str]], values: list[float], queries: list[list[str]]) -> list[float]:
        store = {}
        result = []
        for i in range(len(equations)):
            x,y = equations[i]
            if x not in store:
                store[x] = []
            if y not in store:
                store[y] = []
            store[x].append((y,values[i]))
            store[y].append((x,1/values[i]))
        def search(x,y):
            if x not in store or y not in store:
                return -1.0
            stack = [(x,1)]
            visited = set()
            visited.add(x)
            while stack:
                node,num = stack.pop()
                if node==y:
                    return num
                for j,k in store[node]:
                    if j not in visited:
                        visited.add(j)
                        stack.append((j,num*k))
            return -1.0
        for a,b in queries:
            result.append(search(a,b))
        return result
```

<img width="1879" height="916" alt="image" src="https://github.com/user-attachments/assets/36642b23-05ef-4f0a-9a4f-6ce4c569e97a" />


**1. Problem in my own words:**

Using a list of equations specifying how two variables relate to each other, together with a list specifying the values of these variables, determine the value for each query. If a query cannot be determined from the provided information then return -1.0 for that query.

**2. Key idea/pattern:**

As for the last problem I implemented a depth-first search algorithm and used a dictionary, stack and set. A dictionary was used to store both ways of relating variables and the associated division information. A ‘search’ function was then created to determine the value for each query. Rather than summing values (as was done in the last problem), I multiplied values along a route to determine the value for a particular variable.

3. Step-by-step approach:

1. Initialise an empty dictionary and list – store and result respectively.

2. For each equation, identify the pair of variables x and y.

3. If x and/or y are not keys within store then create an empty list for them.

4. Add entries to store for both x and y – (y,values[i]) for store[x] and (x, 1/values[i]) for store[y].

5. Define a function ‘search’ which accepts variables x and y.

6. If either x and/or y are not keys in store then return -1.0.

7. Initialise a stack with (x, 1) and a set initialised with x to keep track of visited nodes.

8. Whilst there are still items in the stack…

9. Remove the last item from the stack and store the variable (node) and number (num) associated with that item.

10. If node corresponds to y then return num.

11. For each entry in store for node, identify the related variables and the associated division information.

12. For each variable j, if j is not in the visited set then add it to this set and push (j, num*k) onto the stack.

13. If after completing the while-loop the variable y has not been identified then return -1.0.

14. For each query, run the ‘search’ function and add the result to result.

15. Return result.

**4. Walkthrough:**

For example, given equations = [["a","b"],["b","c"]], values = [2.0, 3.0] and queries = [["a","c"], ["b","a"], ["a","e"]], we first form our store dictionary to store the inter-relationships between variables a, b and c (and vice versa). For the first query, our stack initially holds (“a”, 1). We remove this and recognise that a is related to b (via division by 2.0) and add (“b”, 2.0) to the stack. Again removing the last item from the stack we recognise that b is related to c (via division by 3.0) and so multiply 2.0 by 3.0 to produce 6.0 which is added to the stack. As we have now identified variable c we return 6.0. For the second query we recognise that b is directly related to a via division by 0.5 and so 0.5 is returned. For the third query, as variable e is not recognised we return -1.0. Overall, [6.0, 0.5, -1.0] is returned by our programme.

**5. Complexity:**

As mentioned above, time complexity is O(e + q(n+e)) where n is the number of different variables, e is the number of equations and q is the number of queries. Forming the dictionary is O(e) and conducting a depth-first search to process each query takes at most O(n+e) time. As we conduct such a search for every query, we multiply by q to give the overall time complexity. Space complexity is O(n+e+q) as we utilise a dictionary to store information regarding variable inter-relations, a stack and set to implement the depth-first search and a list to store results for each query.

**6. Edge Cases**

Three situations may arise: (i) a variable referenced in a query does not exist; (ii) two existing variables are not related; and (iii) a variable is divided by itself. For case (i) our initial if statement within the ‘search’ function returns -1.0. For case (ii) the while-loop completes without identifying the relevant variable and -1.0 is returned. For case (iii) node will match y on the first iteration and so num (initially 1) is returned.

**7. Attempts and mistakes:**

As I already recognised how to store bi-directional relations between variables using a dictionary (from the last problem) I applied the same technique. At first I struggled to recognise how to determine the division relationship between two variables where they were not directly related. However, I realised that multiplying together the divisions along a route between two variables would provide the necessary information. I also recognised that a fresh stack and set must be defined for each query as each query requires its own individual search to be conducted.
