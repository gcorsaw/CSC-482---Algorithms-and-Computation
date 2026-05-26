import sys 
from collections import defaultdict, deque
#Part 1
class HeapNode:
    def __init__(self, item, priority): #attribute method for HeapNode class(name mangling)
        self.item = item
        self.priority = priority

class MinHeap:
    def __init__(self):
        self.heap = [None]
        self.size = 0
        self.position = {}
    
    def _swap(self, i, j): #swaps the positions of i and j in the heap and stores the heap[i] into a temporary placeholder.
        self.position[self.heap[i].item] = j
        self.position[self.heap[j].item] = i
        temp = self.heap[i]
        self.heap[i] = self.heap[j]
        self.heap[j] = temp

    def _heapify_up(self, index): 
        """"
        checks to see if the current index is greater than 1, if it is, the index
        will be the parent index divided by 2. If the priority of the current 
        index is less than the priority of the 
        parent index, then the two will be swapped and the index will be updated 
        to the parent index. This process will continue until the current index
        is no longer greater than 1 or the priority of the current index is no 
        longer less than the priority of the parent index.
        """
        while index > 1:
            parent = index // 2
            if self.heap[index].priority < self.heap[parent].priority:
                self._swap(index, parent)
                index = parent
            else:
                break
 
    def _heapify_down(self, index): 
        """heapify_down will check to see if 2 * index is less than or equal to the size.
        If this is the case, then left and right will be caluated. The declaration
        of highest_priority will be the use of the index. If the left child is less than 
        or equal to the size and if the heap with left.priority is less than the 
        highest_priority, then the highest_priority will be the left. A similar process 
        will occur with the right child as well. However, if the smallest 
        doesn't equal the index, then we would want to perfrom a swap with index
        and the highest_priority index and the new index will be the highest_priority.
        Otherwise, we're going to break out of the loop."""
        while 2 * index <= self.size:
            left = 2 * index
            right = 2 * index + 1
            highest_priority= index
            if left <= self.size and self.heap[left].priority < self.heap[highest_priority].priority:
                highest_priority = left
            if right <= self.size and self.heap[right].priority < self.heap[highest_priority].priority:
                highest_priority = right
            if highest_priority != index:
                self._swap(index, highest_priority)
                index = highest_priority
            else:
                break

          
    def start_heap(self, max_capacity):
        """
        this initializes the heap using an array of 'Null' values with a size 
        of max_capacity + 1 and it resets the size to 0 and the position to an 
        empty dictionary.
        """
        self.heap = [None] * (max_capacity + 1)
        self.size = 0
        self.position = {}

    def insert(self, item, priority):
        """
        This method will increment the size by 1. It will then create a new node using HeapNode
        and this will make an assocation with the item and its' priority. It will
        then will place this new node at the end of the heap at the index size.
        The position dictionary will be update to map the item to its current
        index. It will then call heapify_up to move the node upward until the order of the heap
        is satisfied.
        """
        self.size += 1
        node = HeapNode(item, priority)
        self.heap[self.size] = node
        self.position[item] = self.size
        self._heapify_up(self.size)

    def find_min(self):
        """This checks to see if the size is equal to 0, if it is 0, then it would
        return Null values. Otherwise, it will return the minimum in index 1"""
        if self.size == 0:
            return None
        return self.heap[1]
    
    def delete_at(self, index):
        if index > self.size: 
            #checks for an invalid index, if the index is invalid, then it would
            #stop in this conditional statement
            return
        #if statement wasn't true, then we would start by storing the heap[index].index in item.
        item = self.heap[index].item 
        del self.position[item] #removes the position[item] from the lookup table
        last = self.heap[self.size]
        self.heap[index] = last
        self.heap[self.size] = None
        self.size -= 1 
        """
        if the index is less than or equal to the size, the last node would be 
        moved to index.it would then proceed to execute the heapify_up 
        and the heapify_down methods with the index to see if it's smaller or 
        larger than the new neighbors.
        """
        if index <= self.size:
            self.position[last.item] = index
            self._heapify_up(index)
            self._heapify_down(index)

    def extract_minimum(self):
        #This will extract the minimum node. If the size is equal to 0, then there
        #is no minimum to be extracted and None is returned. Otherwise, the minimum
        #node at index 1 and is saved before the delete_at method is exectued.
        #delete_at will overwrite index 1 with the last node. The saved minimum_node 
        #will be returned. 
        if self.size == 0:
            return None
        minimum_node = self.heap[1]
        self.delete_at(1)
        return minimum_node
    
    def delete_item(self, item):
        #if the item is not in the position, then the condition statement will return immediately.
        #otherwise the position with the item will be stored into index. Then the delete_at(index)
        #will delete the item at the specified index.
        if item not in self.position:
            return
        index = self.position[item]
        self.delete_at(index)

    def change_priority(self, item, new_priority):
        #The conditional stament behaves similarly to that of the delete_item.
        #Otherwise, the position with the item will be stored into index. Then
        #the _heapify_up(index) and _heapify_down(index) will be used to check
        #to see if the index is smaller or larger than it's neighbors.
        if item not in self.position:
            return
        index = self.position[item]
        self.heap[index].priority = new_priority
        self._heapify_up(index)
        self._heapify_down(index)

    def is_empty(self):
        #checks to see if the size is equal to 0 if the condition is true.
        #otherwise false will be returned.
        return self.size == 0

#Part 2 --> Uncertain about correctness and believe that there's a better way to do it   
INF = float('inf') #creates a variable for positive infinity to be used for Dijkstra's algorithm.

def dijkstra(graph, starting_vertex, number_of_vertices, track_previous=False):
    distance = [INF] * number_of_vertices
    if track_previous:
        """
        if track_previous is true, then previous will be initialized as
        a list of empty lists, one for each vertex, to store the preceeding nodes.
        Otherwise, previous will not have any values.
        """
        previous = [[] for i in range (number_of_vertices)]
    else:
        previous = None
    
    #intializing the distance at the starting vertex as 0.
    distance[starting_vertex] = 0

    """
    creates a MinHeap instacne and initializing it to hold
    at most number_of_vertices elements.
    """
    priority_queue = MinHeap()
    priority_queue.start_heap(number_of_vertices)

    """
    inserts all vertices into the priority queue with their initial
    distances. the starting vertex has distance 0, all others have 
    distance INF.
    """
    for neighbor_vertex in range(number_of_vertices):
        priority_queue.insert(neighbor_vertex, distance[neighbor_vertex])

    """
    This particular loop will lead to checking to see if the priority queue is empty.
    If it is NOT empty, then we will want to extract the minimum and store it into the node
    and create a current_vertex for the item in that current node.
    """
    while not priority_queue.is_empty():
        node = priority_queue.extract_minimum()
        current_vertex = node.item

        """
        for each neighbor of the current vertex, this calculates the alternate
        distance through the current vertex. If the alternate is shorter, it
        would update distance[neighbor], clears and resets previous[neighbor].
        if the alternate distance is equal and previous track are ture, appends
        the current vertex to the previous[neighbor] only if the neighbor is still
        in the queue.
        """
        for(neighbor, weight) in graph[current_vertex]:
            alternate = distance[current_vertex] + weight
               
            if alternate < distance[neighbor]:
                distance[neighbor] = alternate
                if track_previous:
                    previous[neighbor].clear()
                    previous[neighbor].append(current_vertex)
                priority_queue.change_priority(neighbor, alternate)
                
            elif track_previous and alternate == distance[neighbor]:
                if neighbor in priority_queue.position:
                    previous[neighbor].append(current_vertex)

    return distance, previous

def remove_critical_edge(previous, target):
    """removed stores the critical edges as tuples, visited would keep track of all verteices that have been visted,
    queue would be used for BFS and this would start from the target node and work backwards through the previous list
    to find the critical edges"""
    removed = set()
    visited = set()
    queue = deque()
    queue.append(target)
    visited.add(target)

    while queue: 
        current = queue.popleft() #remove and return an element from the left side of the deque.
        for current_vertex in previous[current]:
            removed.add((current_vertex, current))
            if current_vertex not in visited:
                visited.add(current_vertex)
                queue.append(current_vertex)
    """returns the set of critical edges that are going to be removed when the
    second run of Dijkstra's algorithm is executed"""
    return removed

def almost_shortest_path(number_of_vertices, starting_vertex, target, edges):
    graph = defaultdict(list) #creates a graph using a default dictionary (empty)
    #for the current vertex, neighbor, and edge weight in edges, append neighbor
    #and edge weight to the graph using the current_vertex index.
    for(current_vertex, neighbor, edge_weight) in edges:
        graph[current_vertex].append((neighbor, edge_weight))

    
    #initializes distance and previous to use the parameters of the dijkstra method 
    #with the exception of the track_previous being declared as True this is to ensure that we
    #initialize the previous as an list of empty lists, to clear and update 
    #previous[neighbor] and to append previoius[neighbor]
    
    distance, previous = dijkstra(graph, starting_vertex, number_of_vertices, track_previous=True)
    #if the distance of the target is equal to INF, then we would want to return a -1 (last element in a sequcne)
    if distance[target] == INF:
        return -1
    
    removed = remove_critical_edge(previous, target)

    #creates a second graph using a default dictionary list (empty)
    second_graph = defaultdict(list)

    """
    for every current_vertex, neighbor, edge weight in edges, we need to check to see if 
    current vertex and neighbor are not the removed set. If this is true, then we would want
    to append neighbor and edge weight to the second graph.
    """
    for(current_vertex, neighbor, edge_weight) in edges:
        if(current_vertex, neighbor) not in removed:
            second_graph[current_vertex].append((neighbor, edge_weight))

    second_distance, second_previous = dijkstra(second_graph, starting_vertex, number_of_vertices, track_previous=False)

    """If the second distance of targets is equal to infinty, then return the last value
    of the sequence. otherwise return the second distance of the target values."""
    if second_distance[target] == INF:
        return -1
    else:
        return second_distance[target]

def main():
    #reads input as a single string
    input_data = sys.stdin.read().split()
    index = 0

    """If the index is less than the input data length, then we would want to store the vertex_value
     the first value of the next test case while the input_data[index+1] for edges_values 
     would be the second value of the next test case"""
    while index < len(input_data):
        vertex_value = int(input_data[index])
        edges_value = int(input_data[index+1])
        index += 2

        #if vertex and edge values are equal to 0, then we would break out of the if statement
        if vertex_value == 0 and edges_value == 0:
            break
        
        starting_value = int(input_data[index])
        destination_value = int(input_data[index + 1])
        index += 2
        
        edges = [] #this would be used to store the edge values as a tuple of (current_vertex, neighbor, and edge_weight).

        """
        Similar to that of the outer while loop, we would want to check to see if
        i is in range of the edge values. But, we would want to use the current vertex, neighbor,
        edge weight and we would want to increment by 3 instead of 2 for the input_data
        that we are testing because the current_vertex would be associated with the 
        first value, neighbor would be associated with the next value, 
        and edge weight would be the third value.
        """
        for i in range (edges_value):
            current_vertex = int(input_data[index])
            neighbor = int(input_data[index + 1])
            edge_weight = int(input_data[index + 2])
            index += 3
            edges.append((current_vertex, neighbor, edge_weight))
        
        print(almost_shortest_path(vertex_value, starting_value, destination_value, edges))

#if the name is equal to the main method name, then it will run main
if __name__ == "__main__":
    main()