from typing import Optional

import pygame
from pygame import Vector2
from structs import Triangle, Medge, Circle
from copy import deepcopy

pygame.init()

screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Voronoi Live")

# set mouse cursor
pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_CROSSHAIR)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 100)

# constants
THRESHOLD = 10
area_pos = (Vector2(400, -1000), Vector2(-1000, 1000), Vector2(2000, 1000))

points: list[Vector2] = [Vector2(290, 200), Vector2(560, 320), Vector2(300, 410)]
edges: list[Medge] = list()
stack: list[Medge] = list()
triangles: list[Triangle] = list()


def update_vertices(p: list[Vector2]) -> None:
    vertices: list[Medge] = list()
    for n in range(len(p)):
        for h in range(n + 1, len(p)):
            vertices.append(Medge((p[n], p[h])))

    global edges
    edges = vertices


def is_edge_unique(edge: Medge, bad_triangles: list[Triangle]) -> bool:
    count = 0
    for t in bad_triangles:
        for e in t.edges:
            if e == edge:
                count += 1

    return count == 1


def share_common_edge(t_a: Triangle, t_b: Triangle) -> Optional[Medge]:
    for edge_a in t_a.edges:
        for edge_b in t_b.edges:
            if edge_a == edge_b:
                return edge_a

    return None


def is_super_point(v: Vector2) -> bool:
    for s_p in area_pos:
        if v.distance_to(s_p) < 1:
            return True
    return False


def draw():
    screen.fill(WHITE)

    # for t in triangles:
    #     pygame.draw.circle(screen, GREEN, t.circumcircle.center, t.circumcircle.radius, 1)
    #     for v in t.vecs:
    #         pygame.draw.circle(screen, BLACK, v, 5)
    #     for e in t.edges:
    #         pygame.draw.line(screen, BLACK, e[0], e[1], 3)

    for t_a in triangles:
        for t_b in triangles:
            if t_a != t_b and share_common_edge(t_a, t_b):
                a_points = any(is_super_point(v) for v in t_a.vecs)
                b_points = any(is_super_point(v) for v in t_b.vecs)

                if not a_points and not b_points:
                    pygame.draw.line(screen, BLACK, t_a.circumcircle.center, t_b.circumcircle.center, 3)

    pygame.display.flip()


# --- INIT ---
update_vertices(points)
triangle = Triangle(area_pos)
triangles.append(triangle)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            m_pos = Vector2(event.pos)
            changed = False

            # --- left click ---
            # add new point to canvas
            if event.button == 1:
                points.append(m_pos)
                changed = True

            elif event.button == 3:
                old_len = len(points)
                points = [p for p in points if p.distance_to(m_pos) > THRESHOLD]
                if len(points) < old_len:
                    changed = True

            if changed:
                triangles = [Triangle(area_pos)]

                for p in points:
                    bad_triangles = [t for t in triangles if t.circumcircle.contains(p)]

                    polygon: list[Medge] = []
                    for t in bad_triangles:
                        for e in t.edges:
                            if is_edge_unique(e, bad_triangles):
                                polygon.append(e)

                    for t in bad_triangles:
                        triangles.remove(t)

                    for edge in polygon:
                        triangles.append(Triangle((p, edge.p1, edge.p2)))

        update_vertices(points)

    draw()

pygame.quit()
