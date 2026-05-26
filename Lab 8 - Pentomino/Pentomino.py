import sys

def normalize(points):
    min_row = min(row for row,column in points)
    min_column = min(column for row, column in points)
    shifted = sorted((row-min_row, column-min_column) for row, column in points)
    return tuple(shifted)

def rotate90(points):
    #Rotates 90 degrees clockwise: (r, c) -> (c, -r)
    return[(column, -row) for row,column in points]

def flip(points):
    #flip horizonally: (r, c) -> (r, -c)
    return[(row, -column) for row, column in points]

def all_orientations(points):
    #return all distinct orientations of a piece.
    seen = set()
    result = []
    current = points
    for _ in range(4):
        normalized = normalize(current)
        if normalized not in seen:
            seen.add(normalized)
            result.append(normalized)
        flipped = normalize(flip(current))
        if flipped not in seen:
            seen.add(flipped)
            result.append(flipped)
        current = rotate90(current)
    return result

def get_orientations(name, points):
    if name == 'F':
        return F_RESTRICTED
    return all_orientations(points)

def generate_rows(rows, columns):
    #returns a list of sets. each set encodes one legal placement of one piece
    cover_rows = []

    for piece_index, name in enumerate(PIECE_NAMES):
        base = PIECE_BASES[name]
        orientations = get_orientations(name, base)
        for orient in orientations:
            for origin_row in range(rows):
                for origin_column in range(columns):
                    cells = [(origin_row + row, origin_column + column) for row, column in orient]
                    if all(0 <= row < rows and 0<= column < columns for row, column in cells):
                        column_set = [piece_index]
                        for row, column in cells:
                            column_set.append(NUM_PIECES + row * columns + column)
                        cover_rows.append(column_set)
    return cover_rows

class Node:
    __slots__ = ['left', 'right', 'up', 'down', 'column', 'row_id']
    def __init__(self):
        self.left = self.right = self.up = self.down = self.column = None
        self.row_id = -1

class ColumnNode(Node):
    __slots__ = ['size', 'name']
    def __init__(self, name):
        super().__init__()
        self.size = 0
        self.name = name
        self.column = self

class DLX:
    def __init__(self, num_columns):
        self.h = ColumnNode('h')
        self.h.left = self.h.right = self.h
        self.solution_count = 0
        self.solutions = []
        self._store_solutions = False

        self.cols = []
        prev = self.h
        for i in range(num_columns):
            col = ColumnNode(str(i))
            col.up = col.down = col
            col.left = prev
            prev.right = col
            col.right = self.h
            self.h.left = col
            self.cols.append(col)
            prev = col

    def add_row(self, col_indices, row_id):
        nodes = []
        for ci in col_indices:
            col = self.cols[ci]
            node = Node()
            node.column = col
            node.row_id = row_id
            node.up = col.up
            node.down = col
            col.up.down = node
            col.up = node
            col.size += 1
            nodes.append(node)
        if nodes:
            for i, node in enumerate(nodes):
                node.left = nodes[i-1]
                node.right = nodes[(i+1) % len(nodes)]

    def cover(self, col):
        col.right.left = col.left
        col.left.right = col.right
        i = col.down

        while i is not col:
            j = i.right
            while j is not i: 
                j.down.up = j.up
                j.up.down = j.down
                j.column.size -= 1
                j = j.right
            i = i.down
    
    def uncover(self, col):
        i = col.up
        while i is not col:
            j = i.left
            while j is not i:
                j.column.size += 1
                j.down.up = j
                j.up.down = j
                j = j.left
            i = i.up
        col.right.left = col
        col.left.right = col
    
    def choose_column(self):
        min_size = float('inf')
        chosen = None
        c = self.h.right
        while c is not self.h:
            if c.size < min_size:
                min_size = c.size
                chosen = c
            c = c.right
        return chosen
    
    def search(self, k=0, partial=None):
        #Algorithm X recurive search.
        if partial is None:
            partial = []
        if self.h.right is self.h:
            #solution found
            self.solution_count += 1
            if self._store_solutions:
                self.solutions.append(list(partial))
            return
        column = self.choose_column()
        if column.size == 0:
            return #dead end
        
        self.cover(column)
        row = column.down

        while row is not column:
            partial.append(row.row_id)
            j = row.right
            while j is not row:
                self.cover(j.column)
                j = j.right
            
            self.search(k + 1, partial)

            partial.pop()
            j = row.left
            while j is not row:
                self.uncover(j.column)
                j = j.left
            row = row.down
        self.uncover(column)

PIECE_NAMES = ['F','I','L','N','P','T','U','V','W','X','Y','Z']
NUM_PIECES = 12

PIECE_BASES = {
    'F': [(0,1),(1,0),(1,1),(1,2),(2,2)],
    'I': [(0,0),(0,1),(0,2),(0,3),(0,4)],
    'L': [(0,0),(1,0),(2,0),(3,0),(3,1)],
    'N': [(0,1),(1,0),(1,1),(2,0),(3,0)],
    'P': [(0,0),(0,1),(1,0),(1,1),(2,0)],
    'T': [(0,0),(0,1),(0,2),(1,1),(2,1)],
    'U': [(0,0),(0,2),(1,0),(1,1),(1,2)],
    'V': [(0,0),(1,0),(2,0),(2,1),(2,2)],
    'W': [(0,0),(1,0),(1,1),(2,1),(2,2)],
    'X': [(0,1),(1,0),(1,1),(1,2),(2,1)],
    'Y': [(0,1),(1,0),(1,1),(2,1),(3,1)],
    'Z': [(0,0),(0,1),(1,1),(2,1),(2,2)],
}

F_RESTRICTED = [
    normalize([(0,1),(1,0),(1,1),(1,2),(2,2)]),
    normalize(rotate90([(0,1),(1,0),(1,1),(1,2),(2,2)])),
]

CONFIG  = {3: (3,20), 4: (4,15), 5: (5,12), 6: (6,10)}
EXPECTED = {3: 2, 4: 368, 5: 1010, 6: 2339}

def solve(rows, columns):
    print(f"Solving {rows}x{columns} pentomino board...")
    cover_rows = generate_rows(rows, columns)
    print(f" Generated {len(cover_rows)} legal placements (rows in exact cover matrix)")

    num_columns = NUM_PIECES + rows * columns
    dlx = DLX(num_columns)
    for index, row in enumerate(cover_rows):
        dlx.add_row(row, index)
    
    print(f" Running Algorithm X (Dancing Links)...")
    dlx.search()
    print(f" Solutions: {dlx.solution_count}")
    return dlx.solution_count

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python pentomino.py <3|4|5|6>")
        print(" 3 -> 3x20 board (expected 2)")
        print(" 4 -> 4x15 board (expected 368)")
        print(" 5 -> 5x12 board (expected 1010)")
        print(" 6 -> 6x10 board (expected 2339)")
        sys.exit(1)

    key = int(sys.argv[1])
    if key not in CONFIG:
        print(f"Input must be 3, 4, 5, or 6. Got: {key}")
        sys.exit(1)
    
    rows, columns = CONFIG[key]
    count = solve(rows, columns)
    print(f"\nResult: {count}")
    print(f"Expected: {EXPECTED[key]}")
    if count == EXPECTED[key]:
        print("✓ CORRECT!")
    else:
        print("✗ Mismatch — check orientation restrictions.")