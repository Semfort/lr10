def isCorrectRect(rect_points): # [(-3.4, 1),(9.2, 10)]
    if len(rect_points) != 2:
        return False
    
    point1, point2 = rect_points

    if (len(point1) != 2 or len(point2) != 2 or
        not all(isinstance(coord, (int, float)) for coord in point1) or
        not all(isinstance(coord, (int, float)) for coord in point2)):
        return False
    
    x1, y1 = point1
    x2, y2 = point2

    return x1 < x2 and y1 < y2
