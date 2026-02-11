from pygame import Vector2


class Medge:
    """
    Marked Edge - "Medge" class
    """

    def __init__(self, vecs: tuple[Vector2, Vector2]):
        self.vecs = vecs
        self.p1 = vecs[0]
        self.p2 = vecs[1]

    def __getitem__(self, index: int) -> Vector2:
        return self.vecs[index]

    def __eq__(self, other: "Medge") -> bool:  # type: ignore[override]
        return self.vecs[0] == other.vecs[0] and self.vecs[1] == other.vecs[1] or \
            self.vecs[0] == other.vecs[1] and self.vecs[1] == other.vecs[0]


class Circle:
    def __init__(self, center: Vector2, radius: float):
        self.center = center
        self.radius = radius
        self.radius_sq = radius * radius

    def contains(self, other: Vector2) -> bool:
        return self.center.distance_to(other) < self.radius


class Triangle:
    def __init__(self, vecs: tuple[Vector2, Vector2, Vector2]):
        self.vecs = vecs
        self.edges = self.calc_edges()
        self.circumcircle = self.calc_circle()

    def calc_edges(self) -> tuple[Medge, ...]:
        res: list[Medge] = list()
        for n in range(len(self.vecs)):
            for p in range(n + 1, len(self.vecs)):
                edge = Medge((self.vecs[n], self.vecs[p]))
                res.append(edge)

        return tuple(res)

    def __eq__(self, other: "Triangle") -> bool:  # type: ignore[override]
        return self.vecs == other.vecs and self.edges == other.edges

    def calc_circle(self) -> Circle:
        a, b, c = self.vecs
        doubleArea = 2 * (a.x * (b.y - c.y) + b.x * (c.y - a.y) + c.x * (a.y - b.y))

        if abs(doubleArea) < 0.001:
            return Circle(Vector2(0, 0), 0)

        center_x = 1 / doubleArea * (
                (a.x ** 2 + a.y ** 2) * (b.y - c.y) +
                (b.x ** 2 + b.y ** 2) * (c.y - a.y) +
                (c.x ** 2 + c.y ** 2) * (a.y - b.y)
        )

        center_y = 1 / doubleArea * (
                (a.x ** 2 + a.y ** 2) * (c.x - b.x) +
                (b.x ** 2 + b.y ** 2) * (a.x - c.x) +
                (c.x ** 2 + c.y ** 2) * (b.x - a.x)
        )

        center_vec = Vector2(center_x, center_y)
        radius = center_vec.distance_to(a)

        return Circle(center_vec, radius)
