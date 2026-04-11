# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util
from game import Directions
from typing import List

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem: SearchProblem) -> List[Directions]:
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

from util import Stack, Queue, PriorityQueue

def queueBasedSearch(problem: SearchProblem, queue, searchHeuristic=None, costFn=None, isBFS = False) -> List[Directions]:
    parent = {}
    dist = {}
    popped = set()

    init = (problem.getStartState(), None, 0.0)
    if(costFn != None):
        queue.push(init, 0.0)
    else:
        queue.push(init)
    parent[problem.getStartState()] = init
    dist[problem.getStartState()] = 0.0

    retrace = None
    while(not queue.isEmpty()):
        curState = queue.pop()[0]
        popped.add(curState)
        if(problem.isGoalState(curState)):
            retrace = curState
            break
        succ = problem.getSuccessors(curState)
        for edge in succ: # add all succ to queue
            if(costFn == None):
                if(edge[0] in popped):
                    continue
                if(isBFS and edge[0] in parent):
                    continue
                queue.push(edge)
                parent[edge[0]] = (curState, edge[1], edge[2])
            elif((edge[0] not in dist) or (dist[edge[0]] > dist[curState] + costFn(edge))):
                dist[edge[0]] = dist[curState] + costFn(edge)
                heuristicValue = 0.0
                if(searchHeuristic != None):
                    heuristicValue = searchHeuristic(edge[0], problem) 
                queue.push(edge, dist[edge[0]] + heuristicValue)
                parent[edge[0]] = (curState, edge[1], edge[2]) #kind of strange but predecessor edges make it work
    
    retraceEdgeList = []

    while(retrace != problem.getStartState()):
        retraceEdgeList.append(parent[retrace])
        retrace = parent[retrace][0]

    ret = []
    for edge in reversed(retraceEdgeList):
        ret.append(edge[1])
    return ret

def depthFirstSearch(problem: SearchProblem) -> List[Directions]:
    stack = Stack()
    return queueBasedSearch(problem, stack)

def breadthFirstSearch(problem: SearchProblem) -> List[Directions]:
    queue = Queue()
    return queueBasedSearch(problem, queue, isBFS=True)

def uniformCostSearch(problem: SearchProblem) -> List[Directions]:
    pq = PriorityQueue()
    def costFn(edge):
        return edge[2]
    return queueBasedSearch(problem, pq, costFn=costFn)

def nullHeuristic(state, problem=None) -> float:
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic) -> List[Directions]:
    """Search the node that has the lowest combined cost and heuristic first."""
    pq = PriorityQueue()
    def costFn(edge):
        return edge[2]
    return queueBasedSearch(problem, pq, searchHeuristic=heuristic, costFn=costFn)

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
