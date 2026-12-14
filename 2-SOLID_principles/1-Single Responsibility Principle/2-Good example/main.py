from user import User
from userRepository import UserRepository

user_obj= User("Anime", 30, "xyz.com")
user_repo= UserRepository("userDB", "user1", "xyz")

user_obj.get_user_info()

user_repo.save_to_database(user_obj)