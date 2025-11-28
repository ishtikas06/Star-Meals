from enum import Enum

class Role(Enum):
    ADMIN = "admin"
    OWNER = "owner"
    CUSTOMER = "customer"

class FoodCategory(Enum):
    STARTER = "starter"
    MAIN_COURSE = "main_course"
    BEVERAGE = "beverage"
    DESSERT = "dessert"

class SortOrder(str, Enum):
    asc = "asc"
    desc = "desc"

class ResponseMessage: 
    DELETE_RESTAURANT = "Restaurant deleted successfully"
    DELETE_USER = "User deleted successfully"
    ADD_RESTAURANT = "Restaurant added successfully"
    SUBMIT_REVIEW = "Review submitted"
    DELETE_REVIEW = "Review deleted successfully"
    IMAGE_UPLOAD = "Image uploaded successfully"
    UNAUTHORISED = "You are not authorised for this task"
    ADD_DISH = "Dish added successfully"
    REVIEW_ADDED = "Review added successfully"
    DELETE_DISH = "Dish deleted successfully"