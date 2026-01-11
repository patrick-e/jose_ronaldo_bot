from abc import ABC, abstractmethod

class Message(ABC):
    
    
    @abstractmethod
    def rank(self) -> str:
        pass
    
    @abstractmethod
    def ask_points(self) -> str:
        pass
    
    @abstractmethod
    def graphic(self) -> str:
        pass
