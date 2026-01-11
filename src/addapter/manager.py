import os
from src.port.Imanager import points, people
from src.core.database.database import Database
from src.core.settings.config import MANAGER_1, MANAGER_2, MANAGER_EVE

class Points(points):
    def __init__(self, user_id: int):
        self.user_id = user_id

    def add_points(self, points: int, user_mention):
        try:
            if self.user_id == MANAGER_1 or self.user_id == MANAGER_2:
                print(f"adding points on {user_mention}")
                return Database.add_points(user_mention, points)
        except Exception as e:
            return f"Erro ao adicionar pontos: {str(e)}"
        
    def remove_points(self, points: int):
        try:
            if self.user_id ==  MANAGER_1  or self.user_id == MANAGER_2:
                return Database.remove_points(self.user_id, points)
        except Exception as e:
            return f"Erro ao remover pontos: {str(e)}"
        
    def hi(self) -> str:
        try:
            if self.user_id == MANAGER_1 or self.user_id == MANAGER_2:
                return "Olá! Admin tudo bem?"
        except Exception as e:
            return f"Erro ao executar hi: {str(e)}"
        try:
            if self.user_id == MANAGER_EVE:
                return "Eca Evellyn, não fale comigo"
        except Exception as e:
            return f"Erro ao executar hi: {str(e)}"
        
class People(people):
    def __init__(self, user_id: int):
        self.user_id = user_id
        
    def add_person(self):
        if self.user_id ==  MANAGER_1  or self.user_id == MANAGER_2:   
        # In the new schema, adding a person is implicit or can be done by adding 0 points
            return Database.add_person(self.user_id, 0)

    def remove_person(self):
        pass
    
#os.urandom(3).hex() quando precisar gerar cores aleatorias