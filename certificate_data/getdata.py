from abc import ABC, abstractmethod

class Data(ABC):
    @abstractmethod
    def get_data(self):
        pass
    
