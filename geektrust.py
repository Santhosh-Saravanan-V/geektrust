import sys
import heapq
import re

# ================= CONSTANTS =================

GRID_SIZE = 6
INITIAL_POWER = 200

MOVE_COST = 10
TURN_COST = 5

DIRECTIONS = ["N", "E", "S", "W"]

DX = {"N": 0, "E": 1, "S": 0, "W": -1}
DY = {"N": 1, "E": 0, "S": -1, "W": 0}


# ================= DOMAIN =================

class Position:
    def __init__(self, x, y, direction=None):
        self.x = x
        self.y = y
        self.direction = direction


# ================= PATH FINDER =================

class PathFinder:
    def minimum_power_used(self, source, destination):
        pq = []
        visited = set()

        heapq.heappush(pq, (0, source.x, source.y, source.direction))

        while pq:
            power, x, y, direction = heapq.heappop(pq)

            if (x, y, direction) in visited:
                continue
            visited.add((x, y, direction))

            if x == destination.x and y == destination.y:
                return power

            # Turn left
            heapq.heappush(
                pq, (power + TURN_COST, x, y, self.turn_left(direction))
            )

            # Turn right
            heapq.heappush(
                pq, (power + TURN_COST, x, y, self.turn_right(direction))
            )

            # Move forward
            nx = x + DX[direction]
            ny = y + DY[direction]

            if 0 <= nx <= GRID_SIZE and 0 <= ny <= GRID_SIZE:
                heapq.heappush(
                    pq, (power + MOVE_COST, nx, ny, direction)
                )

        return 0

    def turn_left(self, d):
        return DIRECTIONS[(DIRECTIONS.index(d) - 1) % 4]

    def turn_right(self, d):
        return DIRECTIONS[(DIRECTIONS.index(d) + 1) % 4]


# ================= INPUT PARSER =================

class InputParser:
    @staticmethod
    def parse():
        # ✅ Geektrust passes input file as argument
        if len(sys.argv) > 1:
            with open(sys.argv[1], "r") as f:
                raw = f.read().upper()
        else:
            raw = sys.stdin.read().upper()

        numbers = list(map(int, re.findall(r"\d+", raw)))
        directions = re.findall(r"\b[NSEW]\b", raw)

        source = Position(numbers[0], numbers[1], directions[0])
        destination = Position(numbers[2], numbers[3])

        return source, destination


# ================= ENTRY POINT =================

def main():
    source, destination = InputParser.parse()

    finder = PathFinder()
    power_used = finder.minimum_power_used(source, destination)

    remaining_power = INITIAL_POWER - power_used
    print(f"POWER {remaining_power}")


if __name__ == "__main__":
    main()
