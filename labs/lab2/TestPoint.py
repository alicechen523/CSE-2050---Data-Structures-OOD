import unittest
from Point import Point # import class Point from file Point.py

class TestPoint (unittest.TestCase):
    def setUp(self):
        """Create some points for future tests"""
        self.p1 = Point(3,4)
        self.p2 = Point(5,6)
        self.p3 = Point(3,4) #same x and y point as p1
        self.p4 = Point(4,3) #same distance as p1 from the origin but different x and y
        self.p5 = Point(1,1) #different distance from origin
        self.p6 = Point(5,7)
        self.p7 = Point (10,10)

    def test_init(self):
        """Tests that points are initialized with the correct attributes"""
        self.assertEqual(self.p1.x, 3)
        self.assertEqual(self.p1.y, 4)

    def test_eq(self):
        """Returns True if the points have the same x and y attributes"""
        self.assertEqual(self.p1, self.p3)
        self.assertNotEqual(self.p1, self.p2)

    def test_equidistant(self):
        """Returns True if the points are the same distance from the origin"""
        self.assertEqual(self.p1, self.p3)
        self.assertNotEqual(self.p1, self.p4)
        self.assertNotEqual(self.p1, self.p5)

    def test_within(self):
        """Returns True if the points are within distance from each other"""
        self.assertEqual(self.p1.within(5,self.p6), True)
        self.assertNotEqual(self.p1.within(5,self.p7), True)

unittest.main()