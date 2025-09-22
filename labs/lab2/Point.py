class Point:
    def __init__ (self, x, y):
        """Initializes a 2-D point with x and y coordinates"""
        self.x = x
        self.y = y

    def __eq__(self, other):
        """Returns True if the points have the same x and y attributes"""
        return (self.x == other.x) & (self.y == other.y)
    
    def equidistant(self, other):
        """Returns True if the points are the same distance from the origin"""
        return ((self.x**2 + self.y**2)**(1/2)) == ((other.x**2 + other.y**2)**(1/2))
    
    def within(self, distance, other):
        """Returns True if the points are within distance from each other"""
        return (((self.x - other.x)**2 + (self.y - other.y)**2)**(1/2)) < distance

