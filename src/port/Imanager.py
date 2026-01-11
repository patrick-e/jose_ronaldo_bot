from abc import ABC, abstractmethod

class points(ABC):
    @abstractmethod
    def __init__(self, user_id: int):
        self.user_id = user_id

    @abstractmethod
    def add_points(self, points: int):
        pass

    @abstractmethod
    def remove_points(self, points: int):
        pass

class people(ABC):
    @abstractmethod
    def __init__(self, user_id: int):
        self.user_id = user_id

    @abstractmethod
    def add_person(self):
        pass

    @abstractmethod
    def remove_person(self):
        pass
