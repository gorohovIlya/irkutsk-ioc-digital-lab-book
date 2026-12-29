from core.abstract_dto import AbstractDto
from core.validator import Validator
from models.user_model import UserModel


class UserDto(AbstractDto):

    __unique_code: str = ""
    __name: str = ""
    __lastname: str = ""
    __patronymic: str = ""
    __login: str = ""
    __password: str = ""
    __min_length: int = 8

    @property
    def unique_code(self) -> str:
        return self.__unique_code

    @unique_code.setter
    def unique_code(self, value: str) -> None:
        Validator.validate(value, str, "unique_code")
        self.__unique_code = value.strip()

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value: str):
        Validator.validate(value, str, "name")
        self.__name = value.strip()

    @property
    def lastname(self):
        return self.__lastname

    @lastname.setter
    def lastname(self, value: str):
        Validator.validate(value, str, "lastname")
        self.__lastname = value.strip()

    @property
    def patronymic(self):
        return self.__patronymic

    @patronymic.setter
    def patronymic(self, value: str):
        Validator.validate(value, str, "patronymic")
        self.__patronymic = value.strip()

    @property
    def login(self):
        return self.__login

    @login.setter
    def login(self, value: str):
        Validator.validate(value, str, "login")
        self.__login = value.strip()

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, value: str):
        Validator.validate(value, str, "password")
        value = value.strip()
        Validator.incorrect_min_length(value, "password", min_len=self.__min_length)
        self.__password = value

    def from_domain_model(self, source: UserModel):
        Validator.validate(source, UserModel, "from_domain_model")

        dto = UserDto()
        dto.unique_code = source.unique_code
        dto.name = source.name
        dto.lastname = source.lastname
        dto.patronymic = source.patronymic
        dto.login = source.login
        dto.password = source.password

        return dto

    def from_dict(self, source: dict):
        Validator.require_keys(
            source,
            (
                "unique_code", "name", "lastname", "patronymic",
                "login", "password",
            ),
            "source",
        )

        self.unique_code = source["unique_code"]
        self.name = source["name"]
        self.lastname = source["lastname"]
        self.patronymic = source["patronymic"]
        self.login = source["login"]
        self.password = source["password"]

        return self

    def mapping(self, cache: dict):
        super().mapping(cache)

        domain = UserModel()
        domain.unique_code = self.unique_code
        domain.name = self.name
        domain.lastname = self.lastname
        domain.patronymic = self.patronymic
        domain.login = self.login
        domain.password = self.password
        cache[domain.unique_code] = domain

        return domain
