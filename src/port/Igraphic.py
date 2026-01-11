from abc import ABC, abstractmethod

class grafic(ABC):
    @abstractmethod
    def plot_graph(value: list, dates: list):
        pass
