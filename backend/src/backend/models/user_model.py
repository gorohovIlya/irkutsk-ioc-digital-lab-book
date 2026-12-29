from typing import Optional
from core.entity_model import EntityModel
from core.validator import Validator


class UserModel(EntityModel):

    __lastname: str = ""
    __patronymic: str = ""
    __login: str = ""
    __password: str = ""
    __min_length: int = 8

    def __init__(self, name: Optional[str] = None, lastname: Optional[str] = None, patronymic: Optional[str] = None, login: Optional[str] = None, password: Optional[str] = None) -> None:
        super().__init__(name)
        self.lastname = lastname
        self.patronymic = patronymic
        self.login = login
        self.password = password

    @property
    def lastname(self) -> str:
        return self.__lastname

    @lastname.setter
    def lastname(self, value: str) -> None:
        Validator.validate(value, str, "lastname")
        self.__lastname = value.strip()

    @property
    def patronymic(self) -> str:
        return self.__patronymic

    @patronymic.setter
    def patronymic(self, value: str) -> None:
        Validator.validate(value, str, "patronymic")
        self.__patronymic = value.strip()

    @property
    def login(self) -> str:
        return self.__login

    @login.setter
    def login(self, value: str) -> None:
        Validator.validate(value, str, "login")
        self.__login = value.strip()

    @property
    def password(self) -> str:
        return self.__password

    @password.setter
    def password(self, value: str) -> None:
        Validator.validate(value, str, "password")
        value = value.strip()
        Validator.incorrect_min_length(value, "password", min_len=self.__min_length)
        self.__password = value

    @classmethod
    def create(cls,name: str,lastname: str,patronymic: str, login: str,password: str):
        return cls(name=name,lastname=lastname,patronymic=patronymic,login=login,password=password)
