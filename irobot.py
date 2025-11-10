from typing import List, Dict, Callable, Tuple, NamedTuple

GRID_SIZE = 5

WORLD: List[List[bool]] = [[False] * GRID_SIZE for i in range(GRID_SIZE)]


class Position(NamedTuple):
    x: int
    y: int


class IRobot:
    """simple irobot that can move in a 5x5 grid and clean squares"""

    DIRECTION: Dict[str, Callable[[int, int], Tuple[int, int]]] = {
        'right': lambda x, y: (x + 1, y),
        'left': lambda x, y: (x - 1, y),
        'down': lambda x, y: (x, y + 1),
        'up': lambda x, y: (x, y - 1),
    }

    def __init__(self) -> None:
        self.position: Position = Position(0, 0)
        self.is_on = False
        self.face = 'right'

    def turn(self, way: str) -> None:
        """turn the robot to face a direction"""
        if way in self.DIRECTION:
            self.face = way
        else:
            # program should never reach here
            raise Exception("bad direction")

    def go(self, steps: int) -> None:
        """move the robot forward a number of steps in the direction it is facing"""
        for step in range(steps):
            self.position = Position(*self.DIRECTION[self.face](*self.position))
            if self.is_on:
                WORLD[self.position.y][self.position.x] = True

    def turn_on(self) -> None:
        """turn on the robot to start cleaning"""
        self.is_on = True

    def turn_off(self) -> None:
        """turn off the robot to stop cleaning"""
        self.is_on = False


COMMANDS: Dict[str, Callable[[IRobot], None]] = {
    "right": lambda irobot: irobot.turn('right'),
    "left": lambda irobot: irobot.turn('left'),
    "down": lambda irobot: irobot.turn('down'),
    "up": lambda irobot: irobot.turn('up'),
    "on": lambda irobot: irobot.turn_on(),
    "off": lambda irobot: irobot.turn_off(),
}


def print_world() -> None:
    """print the world grid showing cleaned squares"""
    for row in WORLD:
        for square in row:
            if square:
                print('X', end=' ')
            else:
                print('.', end=' ')
        print('\n')


def main() -> None:
    robot = IRobot()
    commands_str = input("Instructions: ")
    commands = commands_str.split(' ')
    for command in commands:
        if command.isnumeric():
            robot.go(int(command))
        elif command in COMMANDS:
            COMMANDS[command](robot)
        else:
            print(f"bad command {command}")
    print_world()


if __name__ == '__main__':
    main()
