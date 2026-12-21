class CountSquares:

    def __init__(self):
        self.point_freq_map = { }

    def add(self, point: List[int]) -> None:
        point = tuple(point)
        if point not in self.point_freq_map.keys():
            self.point_freq_map[point] = 1
        else:
            self.point_freq_map[point] += 1

    def count(self, point: List[int]) -> int:
        x1, y1 = point[0], point[1]
        square_count = 0
        for next_point, next_freq in self.point_freq_map.items():
            x2, y2 = next_point[0], next_point[1]
            if (x1, y1) != (x2, y2):
                side_1 = abs(x2 - x1)
                side_2 = abs(y2 - y1)
                if side_1 == side_2:
                    square_count = square_count + next_freq * self.point_freq_map.get((x2, y1), 0) * self.point_freq_map.get((x1, y2), 0)
        return square_count
