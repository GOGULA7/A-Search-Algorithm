import heapq
from heuristic import heuristic

class Node:

    def __init__(self,state,g,h):

        self.state = state
        self.g = g
        self.h = h
        self.f = g + h

    def __lt__(self,other):

        return self.f < other.f


def astar_search(weights):

    total = sum(weights)
    target = total/2

    open_list=[]
    visited=set()

    start = Node([],0,0)

    heapq.heappush(open_list,start)

    logs=[]

    iteration=0

    while open_list:

        iteration+=1

        current = heapq.heappop(open_list)

        state=current.state
        current_sum=sum(state)

        log = f"""
----------------------------
Iteration: {iteration}
Current state: {state}
Current sum: {current_sum}
g(n): {current.g}
h(n): {current.h}
f(n): {current.f}
"""

        state_tuple = tuple(state)

        if state_tuple in visited:
            continue

        visited.add(state_tuple)

        diff = abs(target-current_sum)

        if diff==0:

            logs.append(log)

            return {
                "output": "\n".join(logs) + f"""

Goal state reached!

Best combination found:
{state}
Sum: {current_sum}
"""
            }

        for w in weights:

            if w not in state:

                new_state = state + [w]

                log += f"Generated state: {new_state}\n"

                g=len(new_state)

                h=heuristic(new_state,target)

                heapq.heappush(open_list,Node(new_state,g,h))

        logs.append(log)

    return {"output":"No solution found"}