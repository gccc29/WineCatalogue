from enum import Enum

class Location_id(Enum):
    LEFT_FRIDGE = "Left wine fridge"
    RIGHT_FRIDGE = "Right wine fridge"
    MAIN_FRIDGE = "Main fridge"
    WINE_RACK = "Wine rack"
    FLOOR = "The floor"


# class Location:
#     def __init__ (self, name: str, isfridge: bool, contents: list[Wine]) -> None:
#         self.name = name
#         self.isfridge = isfridge
#         self.contents = contents
#
#     def add_to_location (self, wine: Wine) -> None:
#         self.contents.append(wine)
