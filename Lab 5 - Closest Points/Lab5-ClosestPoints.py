import sys

class ClosestPoints:
    def __init__(self, points):
        self.points = points

    def find_closest(self):
        if len(self.points) < 2:
            raise ValueError("At least two points are required to find the closest pair.")
        get_x = lambda point: point[0]
        get_y = lambda point: point[1]
        # Python sorted is O(n log n) in both average and worst cases
        points_sorted_by_x = sorted(self.points, key=get_x)
        points_sorted_by_y = sorted(self.points, key=get_y)
        return self.divide_conquer(points_sorted_by_x, points_sorted_by_y)
    
    def filter_points_by_x(self, points_y, left_x):
        """
        Partition the y-sorted list `points_y` into `left_y` and `right_y` by
        membership in `left_x` (the x-sorted left half). We count occurrences
        in `left_x` so duplicate points are assigned correctly.
        """
        # Build a counts map for points that belong to the left side
        point_counter = {}
        for p in left_x:
            point_counter[p] = point_counter.get(p, 0) + 1

        left_y = []
        right_y = []
        
        for p in points_y:
            if point_counter.get(p, 0) > 0:
                left_y.append(p)
                point_counter[p] -= 1
            else:
                right_y.append(p)
        return left_y, right_y


    def divide_conquer(self, point_x:list[tuple[int, int]], point_y: list[tuple[int, int]]):
        if len(point_x) <= 3: 
            return self.brute_force(point_x)
        
        mid_index = len(point_x) // 2 
        left_x = point_x[:mid_index]
        right_x = point_x[mid_index:]
        left_y, right_y  = self.filter_points_by_x(point_y, left_x)

        dist_left, left_point_1, left_point_2 = self.divide_conquer(left_x, left_y) 
        dist_right, right_point_1, right_point_2 = self.divide_conquer(right_x, right_y) 
        if dist_left < dist_right:
            best_distance, best_point_1, best_point_2 = dist_left, left_point_1, left_point_2
        else:
            best_distance, best_point_1, best_point_2 = dist_right, right_point_1, right_point_2
        
        # The mid_x_value is the x value between the last point in the left
        # half and the first point in the right half.
        mid_x_value = (left_x[-1][0] + right_x[0][0]) / 2
        strip_distance, strip_point_1, strip_point_2 = self.strip_scan(point_y, best_distance, mid_x_value)

        if strip_distance < best_distance:
            # The nearest pair of points is in the strip, so we return those
            # points and the distance between them.
            return strip_distance, strip_point_1, strip_point_2
        
        return best_distance, best_point_1, best_point_2
    
    def strip_scan(self, point_y, delta_value, mid_x_value):
        strip = [strip_point for strip_point in point_y if abs(strip_point[0] - mid_x_value) < delta_value]
        
        best_distance = delta_value 
        best_point_1 = None 
        best_point_2 = None
        for i in range(len(strip)):
            for j in range(i + 1, min(i + 8, len(strip))):
                if strip[j][1] - strip[i][1] >= best_distance:
                    break
                distance = self.calculate_distance(strip[i], strip[j])
                if distance < best_distance:
                    best_distance = distance
                    best_point_1 = strip[i]
                    best_point_2 = strip[j]
        return best_distance, best_point_1, best_point_2
    
    def brute_force(self, points):
        """
        Use the naive O(n^2) approach to find the closest pair of points when
        there are 3 or fewer points. For numbers less than or equal to 3 we get
        O(n) or less, which is acceptable for our base case.
        """
        # Initialize best distance to the biggest float value
        best_distance = float('inf') 
        best_point_1 = None
        best_point_2 = None
        point_length = len(points)
        for i in range(0, point_length):
            for j in range(i + 1, point_length):
                distance = self.calculate_distance(points[i], points[j])
                if distance < best_distance:
                    best_distance = distance
                    best_point_1 = points[i]
                    best_point_2 = points[j]
        return best_distance, best_point_1, best_point_2

    def calculate_distance(self, point_a, point_b):
        """
        The distance between two points is the square root of the sum of the
        square of the difference in x and the square of the difference in y.
        A number to the 1/2 power is the same as the square root of that number.
        """
        delta_x = point_a[0] - point_b[0]
        delta_y = point_a[1] - point_b[1]
        return (delta_x**2 + delta_y**2) **0.5 
    
n = int(sys.stdin.readline())
points = []
for _ in range(n):
    x, y = map(int, sys.stdin.readline().split())
    points.append((x, y))
cp = ClosestPoints(points)
distance, p1, p2 = cp.find_closest()
index_p1 = points.index(p1)
index_p2 = points.index(p2)

# Swap the indexes if index_p1 is greater than index_p2 to ensure the smaller
# index is printed first.
if index_p1 > index_p2:
    index_p1, index_p2 = index_p2, index_p1
print(index_p1, index_p2, format(distance, '.6f'))
