import unittest
from hw2 import Profile, Activity, Post, Message, User

class TestProfile(unittest.TestCase):
    """Test cases for the Profile class."""
    def test_init(self):
        """Tests the initialization of a Profile instance"""
        #makes profile
        profile = Profile("alice123", "password1", "Alice", "alice@gmail.com")
        #tests each profile attribute if they are the same
        self.assertEqual(profile.username, "alice123")
        self.assertEqual(profile.password, "password1")
        self.assertEqual(profile.screen_name, "Alice")
        self.assertEqual(profile.email, "alice@gmail.com")
    
    def test_modify_profile(self):
        """Tests if modifying a Profile instance works"""
        #makes profile
        profile = Profile("alice123", "password1", "Alice", "alice@gmail.com")
        #modifies profile
        profile.modify_profile(password = "password2", screen_name = "Alice Chen", email = "alicechen@gmail.com")
        #tests to see if the modifications updated
        self.assertEqual(profile.password, "password2")
        self.assertEqual(profile.screen_name, "Alice Chen")
        self.assertEqual(profile.email, "alicechen@gmail.com")
        

class TestActivity(unittest.TestCase):
    """Test cases for the Activity class."""
    def test_init(self):
        """Tests the initialization of a Activity instance"""
        #creates a user
        self.user = User("alice123", "password1", "Alice", "alice@gmail.com")
        #creates an activity from user
        activity = Activity(self.user, "Content")
        #tests activity user and content to see if they are the same
        self.assertEqual(activity.user, self.user)
        self.assertEqual(activity.content, "Content")

    def test_str(self):
        """Tests the __str__ method"""
        #same user and activity as above
        self.user = User("alice123", "password1", "Alice", "alice@gmail.com")
        activity = Activity(self.user, "Content")
        #tests if the str are the same
        test_str = f"Activity - User: alice123, Content: Content"
        self.assertEqual(str(activity), test_str)
        

class TestPost(unittest.TestCase):
    """Test cases for the Post class."""
    def test_post(self):
        """Tests the creation of posts"""
        #creates user and post
        self.user = User("alice123", "password1", "Alice", "alice@gmail.com")
        post = Post(self.user, "Post Content")
        #tests to see if the user and content are the same as the creation
        self.assertEqual(post.user, self.user)
        self.assertEqual(post.content, "Post Content")


class TestMessage(unittest.TestCase):
    """Test cases for the Message class."""
    def test_message(self):
        """Tests the creation of text messages"""
        #creates receiver and message instance
        receiver = User("alice456", "password2", "Alice2", "alice2@gmail.com")
        message = Message(self, receiver, "Message to Receiver")
        #tests to see if the receiver and the content of the message is correct
        self.assertEqual(message.receiver, receiver)
        self.assertEqual(message.content, "Message to Receiver")


class TestUser(unittest.TestCase):
    """Test cases for the User class."""
    # Add more test cases for other methods and classes
    
    def setUp(self):
        """Tests the initialization of a User instance"""
        self.user = User("user1", "password1", "User One", "user1@example.com")
        self.assertEqual(self.user.profile.username, "user1")
        self.assertEqual(self.user.profile.password, "password1")
        self.assertEqual(self.user.profile.screen_name, "User One")
        self.assertEqual(self.user.profile.email, "user1@example.com")

    def test_create_post(self):
        """Test creating a post for a user."""
        post = self.user.create_post("Test Post Content")
        # Check if the post is added to the user's posts list
        self.assertIn(post, self.user.posts)
        # Check if the user is correct
        self.assertEqual(post.user, self.user)
        # Check if the content of the post is correct
        self.assertEqual(post.content, "Test Post Content")

    def test_send_message(self):
        """Tests the creation of text messages"""
        #creates receiver, and message instance
        receiver = User("alice456", "password2", "Alice2", "alice2@gmail.com")
        message = self.user.send_message(receiver, "Message to Receiver")
        #tests to see if the message is added to the sender's message list
        self.assertIn(message, self.user.messages)
        #tests to see if receiver and message is correct
        self.assertEqual(message.receiver, receiver)
        self.assertEqual(message.content, "Message to Receiver")
    
    def test_modify_profile(self):
        """Tests if modifying a Profile instance works"""
        #makes profile
        profile = Profile("alice123", "password1", "Alice", "alice@gmail.com")
        #modifies profile
        profile.modify_profile(password = "password2", screen_name = "Alice Chen", email = "alicechen@gmail.com")
        #tests to see if the modifications updated
        self.assertEqual(profile.password, "password2")
        self.assertEqual(profile.screen_name, "Alice Chen")
        self.assertEqual(profile.email, "alicechen@gmail.com")

    def test_empty_content_post(self):
        """Tests to see if an empty post will raise a ValueError"""
        #with ValueError, post content is empty
        with self.assertRaises(ValueError):
            self.user.create_post("")
            

    def test_empty_content_message(self):
        """Tests to see if an empty message will raise a ValueError"""
        receiver = User("alice456", "password2", "Alice2", "alice2@gmail.com")
        with self.assertRaises(ValueError):
            self.user.send_message(receiver, "")
            
        

if __name__ == "__main__":
    unittest.main()

