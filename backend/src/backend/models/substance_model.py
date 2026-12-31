from typing import Optional
from core.entity_model import EntityModel
from core.validator import Validator

class SubstanceModel(EntityModel):

    __cas: str = ""
    __molar_mass: float = 0.0
    __amount_of_substance: float = 0.0
    __density: float = 0.0
    __volume: float = 0.0
    __weight: float = 0.0

    __min_cas_len: int = 7
    __max_cas_len: int = 12

    def __init__(self, name: Optional[str] = None, cas: Optional[str] = None,
                 molar_mass: Optional[float] = None, amount_of_substance: Optional[float] = None,
                 density: Optional[float] = None, volume: Optional[float] = None, weight: Optional[float] = None):
        super().__init__(name)
        self.cas = cas
        self.molar_mass = molar_mass
        self.amount_of_substance = amount_of_substance
        self.density = density
        self.volume = volume
        self.weight = weight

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