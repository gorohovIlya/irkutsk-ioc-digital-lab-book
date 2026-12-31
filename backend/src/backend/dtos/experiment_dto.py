from core.abstract_dto import AbstractDto
from core.validator import Validator
from models.experiment_model import ExperimentModel
from datetime import datetime


class ExperimentDto(AbstractDto):

    __unique_code: str = ""
    __name: str = ""
    __project_name: str = ""
    __number: str = ""
    __conducted_at: datetime = None
    __goal: str = ""
    __comment: str = ""
    __result: str = ""
    __updated_at: datetime = None
    __deleted_at: bool = False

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
    def project_name(self) -> str:
        return self.__project_name

    @project_name.setter
    def project_name(self, value: str) -> None:
        Validator.validate(value, str, "project_name")
        self.__project_name = value

    @property
    def number(self) -> str:
        return self.__number

    @number.setter
    def number(self, value: str) -> None:
        Validator.validate(value, str, "number")
        self.__number = value

    @property
    def conducted_at(self) -> datetime:
        return self.__conducted_at

    @conducted_at.setter
    def conducted_at(self, value: datetime) -> None:
        Validator.validate(value, datetime, "conducted_at")
        self.__conducted_at = value

    @property
    def goal(self) -> str:
        return self.__goal

    @goal.setter
    def goal(self, value) -> None:
        Validator.validate(value, str, "goal")
        self.__goal = value

    @property
    def comment(self) -> str:
        return self.__comment

    @comment.setter
    def comment(self, value: str) -> None:
        Validator.validate(value, str, "comment")
        self.__comment = value

    @property
    def result(self) -> str:
        return self.__result

    @result.setter
    def result(self, value: str) -> None:
        Validator.validate(value, str, "result")
        self.__result = value

    @property
    def updated_at(self) -> datetime:
        return self.__updated_at

    @updated_at.setter
    def updated_at(self, value: datetime) -> None:
        Validator.validate(value, datetime, "updated_at")
        self.__updated_at = value

    @property
    def deleted_at(self) -> bool:
        return self.__deleted_at

    @deleted_at.setter
    def deleted_at(self, value: bool) -> None:
        Validator.validate(value, bool, "deleted_at")
        self.__deleted_at = value

    def from_domain_model(self, source: ExperimentModel):
        Validator.validate(source, ExperimentModel, "from_domain_model")

        dto = ExperimentDto()
        dto.unique_code = source.unique_code
        dto.name = source.name
        dto.project_name = source.project_name
        dto.number = source.number
        dto.conducted_at = source.conducted_at
        dto.goal = source.goal
        dto.comment = source.comment
        dto.result = source.result
        dto.updated_at = source.updated_at
        dto.deleted_at = source.deleted_at

        return dto

    def from_dict(self, source: dict):
        Validator.require_keys(
            source,
            (
                "unique_code", "name", "project_name", "number", "conducted_at",
                "goal", "comment", "result", "updated_at", "deleted_at"
            ),
            "source",
        )

        self.unique_code = source["unique_code"]
        self.name = source["name"]
        self.project_name = source["project_name"]
        self.number = source["number"]
        self.conducted_at = source["conducted_at"]
        self.goal = source["goal"]
        self.comment = source["comment"]
        self.result = source["result"]
        self.updated_at = source["updated_at"]
        self.deleted_at = source["deleted_at"]

        return self

    def mapping(self, cache: dict):
        super().mapping(cache)

        domain = ExperimentModel()
        domain.unique_code = self.unique_code
        domain.name = self.name
        domain.project_name = self.project_name
        domain.number = self.number
        domain.conducted_at = self.conducted_at
        domain.goal = self.goal
        domain.comment = self.comment
        domain.result = self.result
        domain.updated_at = self.updated_at
        domain.deleted_at = self.deleted_at
        cache[domain.unique_code] = domain

        return domain
