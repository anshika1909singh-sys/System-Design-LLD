from abc import ABC, abstractmethod

class Food(ABC):
    @abstractmethod
    def prepare(self):
        pass

class Starter(ABC):
    @abstractmethod
    def prepare(self):
        pass

class Main_Course(ABC):
    @abstractmethod
    def prepare(self):
        pass

class Dessert(ABC):
    @abstractmethod
    def prepare(self):
        pass

# ======= North Indian ===================
class PaneerTikka(Starter):
    def prepare(self):
        print("Preparing Panner Tikka (North Indian Starter)")

class ButterChicken(Main_Course):
    def prepare(self):
        print("Preparing Butter Chiken (North Indian Main Course)")

class GulabJamun(Dessert):
    def prepare(self):
        print("Preparing Gulab Jamun (North Indian Dessert)")

# ======= South Indian =========================
class MeduVada(Starter):
    def prepare(self):
        print("Preparing Medu Vada (South Indian Starter)")

class Dosa(Main_Course):
    def prepare(self):
        print("Preparing Dosa (South Indian Main Course)")

class Payasam(Dessert):
    def prepare(self):
        print("Preparing Payasam (South Indian Dessert)")

# ====== Chinese ===============================
class SpringRolls(Starter):
    def prepare(self):
        print("Preparing Spring Rolls (Chinese Starter)")

class FriedRice(Main_Course):
    def prepare(self):
        print("Preparing Fried Rice (Chinese Main Course)")

class FortuneCookie(Dessert):
    def prepare(self):
        print("Preparing Fortune Cookie (Chinese Dessert)")


class CuisineFactory(ABC):
    @abstractmethod
    def create_starter(self):
        pass
    @abstractmethod
    def create_main_course(self):
        pass
    @abstractmethod
    def create_dessert(self):
        pass

class NorthIndianCuisine(CuisineFactory):   
    
    def create_starter(self):
        return PaneerTikka()
    
    def create_main_course(self):
        return ButterChicken()
    
    def create_dessert(self):
        return GulabJamun()

class RestaurantService:
    def __init__(self, factory : CuisineFactory):
        self.__factory = factory

    def create_meal(self):
        starter = self.__factory.create_starter()
        main_course = self.__factory.create_main_course()
        dessert = self.__factory.create_dessert()


        starter.prepare()
        main_course.prepare()
        dessert.prepare()

    def change_cuisine(self, new_factory):
        self.__factory = new_factory

north_indian = NorthIndianCuisine()
restaurant = RestaurantService(north_indian)
restaurant.create_meal()

# Now if we want to add more cuisine we can just copy paste and change the meal name, no need to change restaurant service