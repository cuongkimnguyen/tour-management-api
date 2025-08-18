from abc import ABC, abstractmethod

class IUserRepository(ABC):
    @abstractmethod
    def get_user_by_id(self, user_id: int):
        pass

    @abstractmethod
    def get_user_by_email(self, email: str):
        pass

    @abstractmethod
    def create_user(self, user):
        pass

    @abstractmethod
    def update_user(self, user):
        pass

    @abstractmethod
    def delete_user(self, user_id: int):
        pass

class IRoleRepository(ABC):
    @abstractmethod
    def get_role_by_id(self, role_id: int):
        pass

    @abstractmethod
    def get_role_by_code(self, code: str):
        pass

    @abstractmethod
    def create_role(self, role):
        pass

    @abstractmethod
    def update_role(self, role):
        pass

    @abstractmethod
    def delete_role(self, role_id: int):
        pass