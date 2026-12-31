from core.abstract_dto import AbstractDto
from core.validator import Validator
from models.substance_model import SubstanceModel


class SubstanceDto(AbstractDto):

    __unique_code: str = ""
    __name: str = ""
    __cas: str = ""
    __molar_mass: float = 0.0
    __amount_of_substance: float = 0.0
    __density: float = 0.0
    __volume: float = 0.0
    __weight: float = 0.0

    __min_cas_len: int = 7
    __max_cas_len: int = 12

    @property
    def unique_code(self) -> str:
        return self.__unique_code

    @unique_code.setter
    def unique_code(self, value: str) -> None:
        Validator.validate(value, str, "unique_code")
        self.__unique_code = value.strip()

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        Validator.validate(value, str, "name")
        self.__name = value.strip()

    @property
    def cas(self):
        return self.__cas

    @cas.setter
    def cas(self, value: str):
        Validator.validate(value, str, "cas")
        value = value.strip()
        Validator.incorrect_min_length(value, "cas", min_len=self.__min_cas_len)
        Validator.incorrect_max_length(value, "cas", max_len=self.__max_cas_len)
        self.__cas = value

    @property
    def molar_mass(self):
        return self.__molar_mass

    @molar_mass.setter
    def molar_mass(self, value: float):
        Validator.validate(value, float, "molar_mass")
        self.__molar_mass = value

    @property
    def amount_of_substance(self):
        return self.__amount_of_substance

    @amount_of_substance.setter
    def amount_of_substance(self, value: float):
        Validator.validate(value, float, "amount_of_substance")
        self.__amount_of_substance = value

    @property
    def density(self):
        return self.__density

    @density.setter
    def density(self, value: float):
        Validator.validate(value, float, "density")
        self.__density = value

    @property
    def volume(self):
        return self.__volume

    @volume.setter
    def volume(self, value: float):
        Validator.validate(value, float, "volume")
        self.__volume = value

    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value: float):
        Validator.validate(value, float, "weight")
        self.__weight = value

    def from_domain_model(self, source: SubstanceModel):
        Validator.validate(source, SubstanceModel, "from_domain_model")

        dto = SubstanceDto()
        dto.unique_code = source.unique_code
        dto.name = source.name
        dto.cas = source.cas
        dto.molar_mass = source.molar_mass
        dto.amount_of_substance = source.amount_of_substance
        dto.density = source.density
        dto.volume = source.volume
        dto.weight = source.weight

        return dto

    def from_dict(self, source: dict):
        Validator.require_keys(
            source,
            ("unique_code", "name", "cas", "molar_mass", "amount_of_substance", "density", "volume", "weight"),
            "source",
        )

        self.unique_code = source["unique_code"]
        self.name = source["name"]
        self.cas = source["cas"]
        self.molar_mass = source["molar_mass"]
        self.amount_of_substance = source["amount_of_substance"]
        self.density = source["density"]
        self.volume = source["volume"]
        self.weight = source["weight"]

        return self

    def mapping(self, cache: dict):
        super().mapping(cache)

        domain = SubstanceModel()
        domain.unique_code = self.unique_code
        domain.name = self.name
        domain.cas = self.cas
        domain.molar_mass = self.molar_mass
        domain.amount_of_substance = self.amount_of_substance
        domain.density = self.density
        domain.volume = self.volume
        domain.weight = self.weight
        cache[domain.unique_code] = domain
        return domain
