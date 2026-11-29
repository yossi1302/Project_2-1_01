import os
import models
import math

from panda3d.core import (GeomVertexFormat, GeomVertexData, GeomVertexWriter, GeomTriangles, Geom, GeomNode)

GROUND_Z = -1.0

MEUSE_POINTS = [
    (0, -15), (0, 35)
]

WAY_POINTS = [
    (-6, -15), (-6, 13)
]

RAILWAYS = [
    (23.5, 12.5, 45, 0)
]

ROADS = [
    {"name": "Paul-Henri Spaaklaan", "points": [(4, 15.2), (22, 15.2)], "width": 3.0},
    {"name": "Center", "points": [(-25, 15.2), (-4, 15.2)], "width": 3.0},
    {"name": "City", "points": [(-19, -15), (-19, 13)], "width": 3.0},
    {"name": "Town", "points": [(14, -15), (14, 13)], "width": 2.0},
]

MEUSE_WIDTH = 5.0
QUAY_WIDTH = 1.0
WAY_WIDTH = 2.0

WATER_COLOR = (0.22, 0.38, 0.40, 1)
STONE_COLOR = (0.67, 0.65, 0.59, 1)
WAY_COLOR = (0.82, 0.79, 0.68, 1)

BRIDGE_POSITION = (0, 15.2, 0)

BOATS = [
    (0, 22, 0),
    (0.5, -8, 180)
]

BICYCLES = [
    (-6, 0, 270),
    (-6.5, -13, 90),
]

TREES = [
    (-17, 19.5), (-13, 19.5),
    (-7.5, -2), (-7.5, 1), (-7.5, 4), (-7.5, 7), (-7.5, 10), (-7.5, 13), 
    (4, -14), (4, -11), (4, -8), (4, -5), (4, -2), (4, 1), (4, 4), (4, 7), (4, 10),
    (4, 21), (4, 24), (4, 27), (4, 30),
    (7, -14), (7, -11), (7, -8), (7, -5), (7, -2), (7, 1), (7, 4), (7, 7), (7, 10), (7, 13),
    (22, -14), (22, -11), (22, -8), (22, -5), (22, -2), (22, 1), (22, 4), (22, 7), (22, 10), (22, 13),
]

CITY_HOUSES = [
    # Position, width, depth, floors, color, roof, heading

    ((-23, 25.5, 0), 3.0, 3.0, 4, 0, 1, 90), ((-23, 22.5, 0), 3.0, 3.0, 3, 2, 0, 90), ((-23, 19.5, 0), 3.0, 3.0, 4, 3, 1, 0),
    ((-20, 19.5, 0), 3.0, 3.0, 3, 1, 0, 0),

    ((-19.7, 29.5, 0), 3.4, 4.5, 4, 1, 0, 0),
    ((-16.4, 29.5, 0), 3.0, 4.5, 3, 2, 1, 0),
    ((-13.1, 29.5, 0), 3.4, 4.5, 4, 3, 0, 0),
    ((-9.8, 29.5, 0), 3.0, 4.5, 3, 4, 1, 0),

    ((-7, 25.5, 0), 3.0, 3.0, 3, 3, 0, 270), ((-7, 22.5, 0), 3.0, 3.0, 4, 2, 1, 270), ((-7, 19.5, 0), 3.0, 3.0, 3, 0, 1, 0),
    ((-10, 19.5, 0), 3.0, 3.0, 3, 1, 0, 0),

    ((-23, 11.1, 0), 3.0, 3.4, 4, 0, 0, 90), ((-23, 7.7, 0), 3.0, 3.4, 4, 3, 1, 90), ((-23, 4.3, 0), 3.0, 3.4, 3, 1, 1, 90),
    ((-15, 11.1, 0), 3.0, 3.4, 3, 4, 0, 270), ((-15, 7.7, 0), 3.0, 3.4, 4, 2, 1, 270), ((-15, 4.3, 0), 3.0, 3.4, 4, 0, 1, 270),

    ((10, 11.1, 0), 3.5, 4.0, 2, 0, 0, 90), ((10, 6.7, 0), 3.5, 4.0, 2, 3, 1, 90), ((10, 2.3, 0), 3.5, 4.0, 2, 0, 1, 90),
    ((10, -2.1, 0), 3.5, 4.0, 2, 4, 0, 90), ((10, -6.5, 0), 3.5, 4.0, 2, 2, 1, 90), ((10, -10.9, 0), 3.5, 4.0, 2, 1, 0, 90),

    ((18, 11.1, 0), 3.5, 4.0, 2, 2, 1, 270), ((18, 6.7, 0), 3.5, 4.0, 2, 1, 0, 270), ((18, 2.3, 0), 3.5, 4.0, 2, 4, 1, 270),
    ((18, -2.1, 0), 3.5, 4.0, 2, 0, 0, 270), ((18, -6.5, 0), 3.5, 4.0, 2, 3, 0, 270), ((18, -10.9, 0), 3.5, 4.0, 2, 2, 1, 270),

]

HOUSE_COLORS = [
    (0.65, 0.38, 0.28, 1),
    (0.82, 0.77, 0.65, 1),
    (0.68, 0.30, 0.23, 1),
    (0.70, 0.72, 0.63, 1),
    (0.69, 0.46, 0.33, 1)
]

ROOF_COLORS = [
    (0.24, 0.24, 0.25, 1),
    (0.45, 0.25, 0.19, 1)
]

HOUSE_GLASS = (0.21, 0.30, 0.35, 1)
HOUSE_FRAME = (0.88, 0.86, 0.81, 1)
HOUSE_DOOR = (0.22, 0.17, 0.13, 1)

UNIVERSITY_POSITION = (14, 23, 0)

UNIVERSITY_BEIGE = (0.82, 0.79, 0.68, 1)
UNIVERSITY_BLACK = (0.15, 0.15, 0.16, 1)
UNIVERSITY_GLASS = (0.21, 0.31, 0.38, 1)
UNIVERSITY_FRAME = (0.65, 0.67, 0.68, 1)

CHURCH_POSITION = (-15, -5, 0)

CHURCH_STONE = (0.76, 0.72, 0.63, 1)
CHURCH_RED = (0.62, 0.19, 0.15, 1)
CHURCH_ROOF = (0.24, 0.25, 0.27, 1)
CHURCH_GLASS = (0.19, 0.23, 0.27, 1)
CHURCH_DOOR = (0.28, 0.19, 0.13, 1)

WING_WIDTH = 4.5
WING_DEPTH = 10.0
WING_HEIGHT = 7.0

CENTRAL_SIZE = 5.0
CENTRAL_HEIGHT = 2.5

SPAWN = {"position": (-6, -20), "look_at": (6, 90)}

def add_meuse(render):
    return models.add_path(render, MEUSE_POINTS, MEUSE_WIDTH, WATER_COLOR, z=-0.94)

def add_way(render):
    return models.add_path(render, WAY_POINTS, WAY_WIDTH, WAY_COLOR, z=-0.94)

def add_quays(render):

    distance = (MEUSE_WIDTH + QUAY_WIDTH) / 2
    left = models.offset_polyline(MEUSE_POINTS, distance)
    right = models.offset_polyline(MEUSE_POINTS, -distance)
    models.add_path(render, left, QUAY_WIDTH, STONE_COLOR, z=-0.93)
    models.add_path(render, right, QUAY_WIDTH, STONE_COLOR, z=-0.93)

def add_railway(render, x, y, length, heading=0, ground_z=-1.0):

    BALLAST = (0.45, 0.43, 0.40, 1)
    WOOD = (0.30, 0.22, 0.16, 1)
    STEEL = (0.55, 0.57, 0.60, 1)

    railway = render.attachNewNode("Railway")

    models.add_colored_cube(railway, (0, 0, 0.05), (1.0, length / 2, 0.05), BALLAST)

    spacing = 0.45
    sleeper_count = int(length / spacing)

    for i in range(sleeper_count):

        offset = (i - (sleeper_count - 1) / 2) * spacing

        models.add_colored_cube(railway, (0, offset, 0.15), (0.85, 0.12, 0.05), WOOD)

    for side in (-1, 1):

        models.add_colored_cube(railway, (side * 0.60, 0, 0.27), (0.05, length / 2, 0.07), STEEL)

    railway.flattenStrong()

    railway.setPos(x, y, ground_z)
    railway.setH(heading)

    return railway

def add_house_windows(house, width, depth, floors):

    windows = house.attachNewNode("Windows")

    WINDOW_WIDTH = 0.65
    WINDOW_HEIGHT = 0.95
    FLOOR_HEIGHT = 1.5
    COLUMNS = 3

    for floor in range(1, floors):
        z = (floor + 0.5) * FLOOR_HEIGHT

        for column in range(COLUMNS):

            x = ((column - (COLUMNS - 1) / 2) * width / COLUMNS)

            for side in (-1, 1):
                y = side * (depth / 2 + 0.02)

                # Window frame
                models.add_colored_cube(
                    windows, 
                    (x, y, z), 
                    (WINDOW_WIDTH / 2, 0.025, WINDOW_HEIGHT / 2), 
                    HOUSE_FRAME)

                # Glass
                models.add_colored_cube(
                    windows, 
                    (x, y + side * 0.03, z), 
                    (WINDOW_WIDTH / 2 - 0.05, 0.015, WINDOW_HEIGHT / 2 - 0.05), 
                    HOUSE_GLASS)

                # Vertical crossbar
                models.add_colored_cube(
                    windows,
                    (x, y + side * 0.05, z),
                    (0.025, 0.015, WINDOW_HEIGHT / 2),
                    HOUSE_FRAME)

                # Horizontal crossbar
                models.add_colored_cube(
                    windows,
                    (x, y + side * 0.05, z),
                    (WINDOW_WIDTH / 2, 0.015, 0.025),
                    HOUSE_FRAME)

                # Window sill
                models.add_colored_cube(
                    windows,
                    (x, y + side * 0.06, z - WINDOW_HEIGHT / 2),
                    (WINDOW_WIDTH / 2 + 0.06, 0.08, 0.035),
                    HOUSE_FRAME)

    windows.flattenStrong()

    return windows

def add_gabled_roof(render, position, width, depth, height, color):

    vertices = [
        (-width / 2, -depth / 2, 0), (width / 2, -depth / 2, 0), (0, -depth / 2, height),
        (-width / 2, depth / 2, 0), (width / 2, depth / 2, 0), (0, depth / 2, height)
    ]

    faces = [
        (0, 1, 2), (3, 5, 4), (0, 2, 5), (0, 5, 3),
        (1, 4, 5), (1, 5, 2), (0, 3, 4), (0, 4, 1)
    ]

    vertex_format = GeomVertexFormat.getV3()

    vertex_data = GeomVertexData("Roof", vertex_format, Geom.UHStatic)

    writer = GeomVertexWriter(vertex_data, "vertex")

    for vertex in vertices:
        writer.addData3f(*vertex)

    triangles = GeomTriangles(Geom.UHStatic)

    for face in faces:
        triangles.addVertices(*face)
        triangles.closePrimitive()

    geom = Geom(vertex_data)
    geom.addPrimitive(triangles)

    node = GeomNode("Roof")
    node.addGeom(geom)

    roof = render.attachNewNode(node)

    roof.setPos(*position)
    roof.setColor(*color)
    roof.setTwoSided(True)
    roof.setTextureOff(10)
    roof.setLightOff(10)

    return roof

def add_house_entrance(house, width, depth):

    entrance = house.attachNewNode("Entrance")

    y = -depth / 2 - 0.03

    # Door frame
    models.add_colored_cube(entrance, (width * 0.27, y, 0.65), (0.42, 0.04, 0.65), HOUSE_FRAME)

    # Door
    models.add_colored_cube(entrance, (width * 0.27, y - 0.04, 0.62), (0.35, 0.025, 0.62), HOUSE_DOOR)

    # Door handle
    models.add_colored_cube(entrance, (width * 0.27 - 0.23, y - 0.08, 0.65), (0.035, 0.025, 0.035), HOUSE_FRAME)

    # Shop window frame
    models.add_colored_cube(entrance, (-width * 0.17, y, 0.78), (width * 0.25, 0.03, 0.55), HOUSE_FRAME)

    # Shop window glass
    models.add_colored_cube(entrance, (-width * 0.17, y - 0.04, 0.78), (width * 0.25 - 0.06, 0.025, 0.49), HOUSE_GLASS)

    return entrance

def add_city_house(render, position, width, depth, floors, color, roof_color, heading=0):

    house = render.attachNewNode("CityHouse")

    FLOOR_HEIGHT = 1.5

    height = floors * FLOOR_HEIGHT
    roof_height = width * 0.45

    # Main structure
    models.add_colored_cube(house, (0, 0, height / 2), (width / 2, depth / 2, height / 2), color)

    # Roof
    add_gabled_roof(house, (0, 0, height), width + 0.15, depth + 0.20, roof_height, roof_color)

    # Windows
    add_house_windows(house, width, depth, floors)

    # Ground floor
    add_house_entrance(house, width, depth)

    house.flattenStrong()
    house.setPos(*position)
    house.setH(heading)

    models.place_on_ground(house)

    return house

def add_city_houses(render):

    for position, width, depth, floors, color, roof, heading in CITY_HOUSES:

        add_city_house(
            render,
            position,
            width,
            depth,
            floors,
            HOUSE_COLORS[color],
            ROOF_COLORS[roof],
            heading
        )

def add_university_windows(building, width, depth, height, floors):

    windows = building.attachNewNode("Windows")

    floor_spacing = height / floors
    window_height = 0.55
    window_thickness = 0.025
    frame_spacing = 0.65
    margin = 0.25

    for floor in range(floors):

        z = (floor + 0.5) * floor_spacing

        # Front and rear facades
        band_width = width - 2 * margin
        columns = max(1, int(band_width / frame_spacing))

        for side in (-1, 1):

            y = side * (depth / 2 + window_thickness)

            models.add_colored_cube(windows, (0, y, z), (band_width / 2, window_thickness, window_height / 2), UNIVERSITY_GLASS)

            # Vertical window frames
            for column in range(1, columns):

                x = -band_width / 2 + (column * band_width / columns)

                models.add_colored_cube(windows, (x, y + side * 0.03, z), (0.025, 0.015, window_height / 2), UNIVERSITY_FRAME)

        # Left and right facades
        band_depth = depth - 2 * margin
        columns = max(1, int(band_depth / frame_spacing))

        for side in (-1, 1):

            x = side * (width / 2 + window_thickness)

            models.add_colored_cube(windows, (x, 0, z), (window_thickness, band_depth / 2, window_height / 2), UNIVERSITY_GLASS)

            # Vertical window frames
            for column in range(1, columns):

                y = -band_depth / 2 + (column * band_depth / columns)

                models.add_colored_cube(windows, (x + side * 0.03, y, z), (0.015, 0.025, window_height / 2), UNIVERSITY_FRAME)

    windows.flattenStrong()

    return windows

def add_university_wing(render, position):

    wing = render.attachNewNode("UniversityWing")

    models.add_colored_cube(wing, (0, 0, WING_HEIGHT / 2), (WING_WIDTH / 2, WING_DEPTH / 2, WING_HEIGHT / 2), UNIVERSITY_BEIGE)
    models.add_colored_cube(wing, (0, 0, WING_HEIGHT + 0.05), (WING_WIDTH / 2, WING_DEPTH / 2, 0.05), UNIVERSITY_BEIGE)

    add_university_windows(wing, WING_WIDTH, WING_DEPTH, WING_HEIGHT, floors=5)

    wing.setPos(*position)

    return wing

def add_university_door(building, width, depth):

    door = building.attachNewNode("Entrance")

    DOOR_WIDTH = 1.6
    DOOR_HEIGHT = 1.8
    FRAME_WIDTH = 0.05

    y = -depth / 2 - 0.08

    models.add_colored_cube(door, (0, y, DOOR_HEIGHT / 2), (DOOR_WIDTH / 2 + FRAME_WIDTH, 0.06, DOOR_HEIGHT / 2), UNIVERSITY_FRAME)

    for side in (-1, 1):

        models.add_colored_cube(door, 
                                (side * DOOR_WIDTH / 4, y - 0.06, DOOR_HEIGHT / 2), 
                                (DOOR_WIDTH / 4 - FRAME_WIDTH, 0.025, DOOR_HEIGHT / 2 - FRAME_WIDTH), 
                                UNIVERSITY_GLASS)

        models.add_colored_cube(door, (side * 0.12, y - 0.10, 0.95), (0.025, 0.035, 0.15), UNIVERSITY_FRAME)

    return door

def add_university_center(render, position):

    center = render.attachNewNode("UniversityCenter")

    models.add_colored_cube(center, (0, 0, CENTRAL_HEIGHT / 2), (CENTRAL_SIZE / 2, CENTRAL_SIZE / 2, CENTRAL_HEIGHT / 2), UNIVERSITY_BLACK)
    models.add_colored_cube(center, (0, 0, CENTRAL_HEIGHT + 0.05), (CENTRAL_SIZE / 2, CENTRAL_SIZE / 2, 0.05), UNIVERSITY_BLACK)

    add_university_windows(center, CENTRAL_SIZE, CENTRAL_SIZE, CENTRAL_HEIGHT, floors=1)

    add_university_door(center, CENTRAL_SIZE, CENTRAL_SIZE)

    center.setPos(*position)

    return center

def add_university(render, position):

    university = render.attachNewNode("University")

    wing_offset = (WING_WIDTH + CENTRAL_SIZE) / 2
    center_offset = 0

    # Left wing
    add_university_wing(university, (-wing_offset, 0, 0))
    # Right wing
    add_university_wing(university, (wing_offset, 0, 0))
    # Central black building
    add_university_center(university, (0, center_offset, 0))

    university.flattenStrong()
    university.setPos(*position)

    models.place_on_ground(university)

    return university

def add_church_tower_details(church, tower_y, width):

    details = church.attachNewNode("TowerDetails")

    for side in (-1, 1):

        # Front and rear bell openings
        models.add_colored_cube(
            details,
            (0, tower_y + side * (width / 2 + 0.03), 8.6),
            (0.45, 0.04, 0.85),
            CHURCH_GLASS
        )

        # Side bell openings
        models.add_colored_cube(
            details,
            (side * (width / 2 + 0.03), tower_y, 8.6),
            (0.04, 0.45, 0.85),
            CHURCH_GLASS
        )

        # Small tower windows
        for z in (3.8, 6.3):

            models.add_colored_cube(
                details,
                (side * (width / 2 + 0.03), tower_y, z),
                (0.04, 0.20, 0.50),
                CHURCH_GLASS
            )

    # Main entrance
    front_y = tower_y - width / 2 - 0.04

    models.add_colored_cube(
        details,
        (0, front_y, 0.95),
        (0.75, 0.05, 0.95),
        CHURCH_STONE
    )

    models.add_colored_cube(
        details,
        (0, front_y - 0.06, 0.85),
        (0.60, 0.04, 0.85),
        CHURCH_DOOR
    )

    # Pointed entrance top
    top = models.add_colored_cube(
        details,
        (0, front_y - 0.06, 1.7),
        (0.4243, 0.04, 0.4243),
        CHURCH_DOOR
    )

    top.setP(45)

    details.flattenStrong()

    return details

def add_pyramid(render, position, width, depth, height, color):

    vertices = [
        (-width / 2, -depth / 2, 0),
        ( width / 2, -depth / 2, 0),
        ( width / 2,  depth / 2, 0),
        (-width / 2,  depth / 2, 0),
        (0, 0, height)
    ]

    faces = [
        (0, 1, 4),
        (1, 2, 4),
        (2, 3, 4),
        (3, 0, 4),
        (0, 2, 1),
        (0, 3, 2)
    ]

    vertex_data = GeomVertexData(
        "Pyramid",
        GeomVertexFormat.getV3(),
        Geom.UHStatic
    )

    writer = GeomVertexWriter(vertex_data, "vertex")

    for vertex in vertices:
        writer.addData3f(*vertex)

    triangles = GeomTriangles(Geom.UHStatic)

    for face in faces:
        triangles.addVertices(*face)
        triangles.closePrimitive()

    geom = Geom(vertex_data)
    geom.addPrimitive(triangles)

    node = GeomNode("Pyramid")
    node.addGeom(geom)

    pyramid = render.attachNewNode(node)

    pyramid.setPos(*position)
    pyramid.setColor(*color)
    pyramid.setTwoSided(True)
    pyramid.setTextureOff(10)
    pyramid.setLightOff(10)

    return pyramid

def add_church_windows(church, width, depth):

    windows = church.attachNewNode("ChurchWindows")

    for side in (-1, 1):

        x = side * (width / 2 + 0.025)

        for y in (-3, -1, 1, 3):

            # Stone window frame
            models.add_colored_cube(
                windows,
                (x, y, 2.6),
                (0.04, 0.48, 1.05),
                CHURCH_STONE
            )

            # Pointed window top
            top = models.add_colored_cube(
                windows,
                (x, y, 3.65),
                (0.04, 0.34, 0.34),
                CHURCH_STONE
            )

            top.setR(45)

            # Glass
            models.add_colored_cube(
                windows,
                (x + side * 0.05, y, 2.6),
                (0.025, 0.35, 0.95),
                CHURCH_GLASS
            )

            # Pointed glass top
            top = models.add_colored_cube(
                windows,
                (x + side * 0.05, y, 3.55),
                (0.025, 0.2475, 0.2475),
                CHURCH_GLASS
            )

            top.setR(45)

            # Vertical window divider
            models.add_colored_cube(
                windows,
                (x + side * 0.08, y, 2.6),
                (0.02, 0.035, 0.95),
                CHURCH_STONE
            )

        # Stone buttresses
        for y in (-4, -2, 0, 2, 4):

            models.add_colored_cube(
                windows,
                (side * (width / 2 + 0.15), y, 1.9),
                (0.30, 0.20, 1.9),
                CHURCH_STONE
            )

    windows.flattenStrong()

    return windows

def add_church(render, position, heading=90):

    church = render.attachNewNode("Church")

    NAVE_WIDTH = 5.0
    NAVE_DEPTH = 9.0
    NAVE_HEIGHT = 4.5

    TOWER_WIDTH = 3.0
    TOWER_HEIGHT = 10.0
    SPIRE_HEIGHT = 3.5

    tower_y = -(NAVE_DEPTH + TOWER_WIDTH) / 2

    # Main nave
    models.add_colored_cube(
        church,
        (0, 0, NAVE_HEIGHT / 2),
        (NAVE_WIDTH / 2, NAVE_DEPTH / 2,
         NAVE_HEIGHT / 2),
        CHURCH_STONE
    )

    # Nave roof
    add_gabled_roof(
        church,
        (0, 0, NAVE_HEIGHT),
        NAVE_WIDTH + 0.2,
        NAVE_DEPTH + 0.2,
        2.0,
        CHURCH_ROOF
    )

    # Red tower
    models.add_colored_cube(
        church,
        (0, tower_y, TOWER_HEIGHT / 2),
        (TOWER_WIDTH / 2, TOWER_WIDTH / 2,
         TOWER_HEIGHT / 2),
        CHURCH_RED
    )

    # Decorative tower cornices
    for z in (2.5, 5.0, 7.5, 9.9):

        models.add_colored_cube(
            church,
            (0, tower_y, z),
            (TOWER_WIDTH / 2 + 0.12,
             TOWER_WIDTH / 2 + 0.12, 0.10),
            CHURCH_RED
        )

    # Tower spire
    add_pyramid(
        church,
        (0, tower_y, TOWER_HEIGHT),
        TOWER_WIDTH + 0.2,
        TOWER_WIDTH + 0.2,
        SPIRE_HEIGHT,
        CHURCH_ROOF
    )

    # Cross
    cross_z = TOWER_HEIGHT + SPIRE_HEIGHT

    models.add_colored_cube(
        church,
        (0, tower_y, cross_z + 0.35),
        (0.05, 0.05, 0.35),
        CHURCH_ROOF
    )

    models.add_colored_cube(
        church,
        (0, tower_y, cross_z + 0.45),
        (0.25, 0.05, 0.05),
        CHURCH_ROOF
    )

    # Windows and buttresses
    add_church_windows(
        church, NAVE_WIDTH, NAVE_DEPTH
    )

    # Tower windows and entrance
    add_church_tower_details(
        church, tower_y, TOWER_WIDTH
    )

    church.flattenStrong()
    church.setPos(*position)
    church.setH(heading)

    models.place_on_ground(church)

    return church

def add_bridge_arch(render, x, y, radius, width, color):

    segments = 16
    thickness = 0.18
    arch_z = 0.15

    segment_length = (2 * radius * math.sin(math.pi / (2 * segments)))

    for i in range(segments):

        angle = (i + 0.5) * math.pi / segments

        px = x + radius * math.cos(angle)
        pz = arch_z + radius * math.sin(angle)

        stone = models.add_colored_cube(
            render,
            (px, y, pz),
            (thickness / 2,
             width / 2,
             segment_length / 2 + 0.025),
            color
        )

        stone.setR(-math.degrees(angle))

def add_bridge(render, position, heading=0):

    bridge = render.attachNewNode("Bridge")

    STONE = (0.67, 0.65, 0.59, 1)
    DECK = (0.48, 0.46, 0.42, 1)
    COPING = (0.78, 0.75, 0.68, 1)

    LENGTH = 8.0
    WIDTH = 2.5
    HEIGHT = 1.5

    # Bridge deck
    models.add_colored_cube(
        bridge,
        (0, 0, HEIGHT),
        (LENGTH / 2, WIDTH / 2, 0.15),
        STONE
    )

    # Walking surface
    models.add_colored_cube(
        bridge,
        (0, 0, HEIGHT + 0.17),
        (LENGTH / 2, WIDTH / 2 - 0.12, 0.02),
        DECK
    )

    # Stone arches
    for x in (-2.4, 0, 2.4):

        add_bridge_arch(
            bridge, x, 0, 1.1, WIDTH, STONE
        )

    # Bridge pillars
    for x in (-3.6, -1.2, 1.2, 3.6):

        models.add_colored_cube(
            bridge,
            (x, 0, 0.65),
            (0.15, WIDTH / 2, 0.65),
            STONE
        )

    # Parapets
    for side in (-1, 1):

        y = side * (WIDTH / 2 - 0.08)

        models.add_colored_cube(
            bridge,
            (0, y, HEIGHT + 0.38),
            (LENGTH / 2, 0.08, 0.23),
            STONE
        )

        # Parapet coping
        models.add_colored_cube(
            bridge,
            (0, y, HEIGHT + 0.64),
            (LENGTH / 2, 0.12, 0.04),
            COPING
        )

    # Access ramps
    for side in (-1, 1):

        ramp = models.add_colored_cube(
            bridge,
            (side * 5.2, 0, 0.84),
            (1.45, WIDTH / 2, 0.12),
            STONE
        )

        ramp.setR(side * 35)

    bridge.flattenStrong()
    bridge.setPos(*position)
    bridge.setH(heading)

    models.place_on_ground(bridge, GROUND_Z)

    return bridge

def add_boat_hull(render, color):

    vertices = [
        (-0.65, -1.8, 0),
        (0.65, -1.8, 0),
        (0.65, 1.2, 0),
        (0, 2.0, 0),
        (-0.65, 1.2, 0),

        (-0.85, -1.8, 0.45),
        (0.85, -1.8, 0.45),
        (0.85, 1.2, 0.45),
        (0, 2.4, 0.45),
        (-0.85, 1.2, 0.45)
    ]

    faces = [
        (0, 2, 1),
        (0, 3, 2),
        (0, 4, 3),

        (5, 6, 7),
        (5, 7, 8),
        (5, 8, 9)
    ]

    # Hull sides
    for i in range(5):

        j = (i + 1) % 5

        faces.append((i, j, j + 5))
        faces.append((i, j + 5, i + 5))

    vertex_data = GeomVertexData(
        "BoatHull",
        GeomVertexFormat.getV3(),
        Geom.UHStatic
    )

    writer = GeomVertexWriter(vertex_data, "vertex")

    for vertex in vertices:
        writer.addData3f(*vertex)

    triangles = GeomTriangles(Geom.UHStatic)

    for face in faces:
        triangles.addVertices(*face)
        triangles.closePrimitive()

    geom = Geom(vertex_data)
    geom.addPrimitive(triangles)

    node = GeomNode("BoatHull")
    node.addGeom(geom)

    hull = render.attachNewNode(node)

    hull.setColor(*color)
    hull.setTwoSided(True)
    hull.setTextureOff(10)
    hull.setLightOff(10)

    return hull

def add_boat(render, x, y, heading=0):

    boat = render.attachNewNode("Boat")

    WHITE = (0.91, 0.90, 0.86, 1)
    BLUE = (0.16, 0.26, 0.40, 1)
    GLASS = (0.23, 0.36, 0.45, 1)
    GREY = (0.65, 0.65, 0.65, 1)

    # Hull
    add_boat_hull(boat, BLUE)

    # Main cabin
    models.add_colored_cube(
        boat,
        (0, -0.2, 0.85),
        (0.70, 1.35, 0.40),
        WHITE
    )

    # Cabin roof
    models.add_colored_cube(
        boat,
        (0, -0.2, 1.30),
        (0.77, 1.42, 0.05),
        WHITE
    )

    # Side windows
    for side in (-1, 1):

        for i in range(6):

            models.add_colored_cube(
                boat,
                (side * 0.715, -1.25 + i * 0.42, 0.9),
                (0.025, 0.16, 0.23),
                GLASS
            )

    # Front and rear windows
    for side in (-1, 1):

        models.add_colored_cube(
            boat,
            (0, -0.2 + side * 1.37, 0.9),
            (0.52, 0.025, 0.23),
            GLASS
        )

    # Wheelhouse
    models.add_colored_cube(
        boat,
        (0, 0.65, 1.58),
        (0.45, 0.40, 0.23),
        WHITE
    )

    # Wheelhouse front window
    models.add_colored_cube(
        boat,
        (0, 1.07, 1.6),
        (0.36, 0.025, 0.14),
        GLASS
    )

    # Wheelhouse side windows
    for side in (-1, 1):

        models.add_colored_cube(
            boat,
            (side * 0.47, 0.65, 1.6),
            (0.025, 0.30, 0.14),
            GLASS
        )

    # Wheelhouse roof
    models.add_colored_cube(
        boat,
        (0, 0.65, 1.85),
        (0.50, 0.45, 0.04),
        WHITE
    )

    # Flagpole
    models.add_colored_cube(
        boat,
        (0, -1.5, 1.55),
        (0.025, 0.025, 0.45),
        GREY
    )

    # Dutch flag
    flag_colors = [
        (0.20, 0.32, 0.65, 1),
        (0.95, 0.95, 0.95, 1),
        (0.75, 0.15, 0.15, 1)
    ]

    for i, color in enumerate(flag_colors):

        models.add_colored_cube(
            boat,
            (0.20, -1.5, 1.75 + i * 0.10),
            (0.20, 0.015, 0.05),
            color
        )

    boat.flattenStrong()
    boat.setPos(x, y, -1.04)
    boat.setH(heading)

    return boat

def add_bar(render, start, end, thickness, color):

    dx = end[0] - start[0]
    dy = end[1] - start[1]
    dz = end[2] - start[2]

    length = math.sqrt(dx**2 + dy**2 + dz**2)

    if length == 0:
        return None

    midpoint = (
        (start[0] + end[0]) / 2,
        (start[1] + end[1]) / 2,
        (start[2] + end[2]) / 2
    )

    bar = models.add_colored_cube(
        render,
        midpoint,
        (thickness / 2, length / 2, thickness / 2),
        color
    )

    bar.lookAt(*end)

    return bar

def add_bicycle_wheel(render, x, radius):

    RUBBER = (0.10, 0.10, 0.11, 1)
    METAL = (0.65, 0.67, 0.69, 1)

    segments = 24

    # Tire and rim
    for i in range(segments):

        angle1 = 2 * math.pi * i / segments
        angle2 = 2 * math.pi * (i + 1) / segments

        start = (
            x + radius * math.cos(angle1),
            0,
            radius + radius * math.sin(angle1)
        )

        end = (
            x + radius * math.cos(angle2),
            0,
            radius + radius * math.sin(angle2)
        )

        add_bar(render, start, end, 0.065, RUBBER)

    # Spokes
    for i in range(12):

        angle = 2 * math.pi * i / 12

        end = (
            x + (radius - 0.035) * math.cos(angle),
            0,
            radius + (radius - 0.035) * math.sin(angle)
        )

        add_bar(
            render,
            (x, 0, radius),
            end,
            0.012,
            METAL
        )

    # Wheel hub
    models.add_colored_cube(
        render,
        (x, 0, radius),
        (0.045, 0.065, 0.045),
        METAL
    )

def add_bicycle(render, x, y, heading=0):

    bicycle = render.attachNewNode("Bicycle")

    FRAME = (0.18, 0.43, 0.34, 1)
    METAL = (0.65, 0.67, 0.69, 1)
    BLACK = (0.12, 0.12, 0.13, 1)

    RADIUS = 0.34

    # Wheels
    add_bicycle_wheel(bicycle, -0.55, RADIUS)
    add_bicycle_wheel(bicycle, 0.55, RADIUS)

    # Frame connection points
    rear = (-0.55, 0, 0.34)
    front = (0.55, 0, 0.34)
    pedal = (-0.05, 0, 0.35)
    seat = (-0.25, 0, 0.80)
    steering = (0.38, 0, 0.82)
    low_frame = (0.25, 0, 0.52)

    # Main frame
    connections = [
        (rear, pedal),
        (rear, seat),
        (seat, pedal),
        (pedal, low_frame),
        (low_frame, steering),
        (steering, front)
    ]

    for start, end in connections:

        add_bar(
            bicycle, start, end, 0.055, FRAME
        )

    # Seat post
    add_bar(
        bicycle,
        seat,
        (-0.28, 0, 0.94),
        0.035,
        METAL
    )

    # Saddle
    models.add_colored_cube(
        bicycle,
        (-0.30, 0, 0.95),
        (0.12, 0.075, 0.035),
        BLACK
    )

    # Handlebar stem
    add_bar(
        bicycle,
        steering,
        (0.33, 0, 1.02),
        0.035,
        METAL
    )

    # Handlebar
    add_bar(
        bicycle,
        (0.33, -0.22, 1.02),
        (0.33, 0.22, 1.02),
        0.035,
        METAL
    )

    # Handlebar grips
    for side in (-1, 1):

        models.add_colored_cube(
            bicycle,
            (0.33, side * 0.20, 1.02),
            (0.025, 0.065, 0.025),
            BLACK
        )

    # Pedals
    for side in (-1, 1):

        add_bar(
            bicycle,
            pedal,
            (-0.05, side * 0.12, 0.35),
            0.025,
            METAL
        )

        models.add_colored_cube(
            bicycle,
            (-0.05, side * 0.15, 0.35),
            (0.08, 0.045, 0.02),
            BLACK
        )

    bicycle.flattenStrong()
    bicycle.setPos(x, y, GROUND_Z)
    bicycle.setH(heading)

    return bicycle

def load_maastricht(render, loader):

    models.add_ground(render)
    models.add_roads(render, ROADS)
    add_meuse(render)
    add_way(render)
    add_quays(render)

    for x, y, length, heading in RAILWAYS:
        add_railway(render, x, y, length, heading, GROUND_Z)

    add_city_houses(render)
    models.add_trees(render, TREES, GROUND_Z)
    add_university(render, UNIVERSITY_POSITION)
    add_church(render, CHURCH_POSITION)
    add_bridge(render, BRIDGE_POSITION)

    for x, y, heading in BOATS:
        add_boat(render, x, y, heading)

    for x, y, heading in BICYCLES:
        add_bicycle(render, x, y, heading)

    return
