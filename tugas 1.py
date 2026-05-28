import math

class Shape:
    color: str = "red"
    filled: bool = True

    def __init__(self, color: str, filled: bool):
        self.color = color
        self.filled = filled

    def getColor(self) -> str:
        return self.color

    def setColor(self, color: str) -> None:
        self.color = color

    def isFilled(self) -> bool:
        return self.filled

    def setFilled(self, filled: bool) -> None:
        self.filled = filled

    def __str__(self) -> str:
        return f"Shape[color={self.color}, filled={self.filled}]"


class Circle(Shape):
    radius: float = 1.0

    def __init__(self, radius: float, color: str, filled: bool):
        super().__init__(color, filled)
        self.radius = radius

    def getRadius(self) -> float:
        return self.radius

    def setRadius(self, radius: float) -> None:
        self.radius = radius

    def getArea(self) -> float:
        return math.pi * self.radius ** 2

    def __str__(self) -> str:
        return f"Circle[{super().__str__()}, radius={self.radius}]"


class Rectangle(Shape):
    width: float = 1.0
    length: float = 1.0

    def __init__(self, width: float, length: float, color: str, filled: bool):
        super().__init__(color, filled)
        self.width = width
        self.length = length

    def getWidth(self) -> float:
        return self.width

    def setWidth(self, width: float) -> None:
        self.width = width

    def getLength(self) -> float:
        return self.length

    def setLength(self, length: float) -> None:
        self.length = length

    def getArea(self) -> float:
        return self.width * self.length

    def __str__(self) -> str:
        return f"Rectangle[{super().__str__()}, width={self.width}, length={self.length}]"


class Square(Rectangle):
    def __init__(self, side: float, color: str, filled: bool):
        super().__init__(side, side, color, filled)

    def getSide(self) -> float:
        return self.width

    def setSide(self, side: float) -> None:
        self.width = side
        self.length = side

    def setWidth(self, side: float) -> None:
        self.width = side
        self.length = side

    def setLength(self, side: float) -> None:
        self.width = side
        self.length = side

    def __str__(self) -> str:
        return f"Square[{super().__str__()}]"