from typing import Optional
from datetime import datetime

from core.entity_model import EntityModel
from core.validator import Validator


class ExperimentModel(EntityModel):

    __project_name: str = ""
    __number: str = ""
    __conducted_at: datetime = None
    __goal: str = ""
    __comment: str = ""
    __result: str = ""
    __updated_at: datetime = None
    __deleted_at: bool = False

    def __init__(self,
                 name: Optional[str] = None, project_name: Optional[str] = None, number: Optional[str] = None,
                 conducted_at: Optional[datetime] = None, goal: Optional[str] = None,
                 comment: Optional[str] = None, result: Optional[str] = None,
                 updated_at: Optional[datetime] = None, deleted_at: Optional[bool] = None):
        super().__init__(name)
        if project_name is not None:
            self.project_name = project_name
        if number is not None:
            self.number = number
        if conducted_at is not None:
            self.conducted_at = conducted_at
        if goal is not None:
            self.goal = goal
        if comment is not None:
            self.comment = comment
        if result is not None:
            self.result = result
        if updated_at is not None:
            self.updated_at = updated_at
        if deleted_at is not None:
            self.deleted_at = deleted_at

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
