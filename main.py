import collision


print(collision.isCorrectRect([(-3.4, 1),(9.2, 10)]))
print(collision.isCollisionRect([(-3.4, 1),(9.2, 10)], [(-3.4, 1),(9.2, 10)]))
print(collision.intersectionAreaRect([(-3, 1), (9, 10)], [(-7, 0), (13, 12)]))
