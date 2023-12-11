from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GenderEnumProto(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    male: _ClassVar[GenderEnumProto]
    female: _ClassVar[GenderEnumProto]

class BodyConditionEnumProto(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    underWeight: _ClassVar[BodyConditionEnumProto]
    normalWeight: _ClassVar[BodyConditionEnumProto]
    overWeight: _ClassVar[BodyConditionEnumProto]

class FitnessEnumProto(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    lessActive: _ClassVar[FitnessEnumProto]
    semiActive: _ClassVar[FitnessEnumProto]
    active: _ClassVar[FitnessEnumProto]
    highlyActive: _ClassVar[FitnessEnumProto]
male: GenderEnumProto
female: GenderEnumProto
underWeight: BodyConditionEnumProto
normalWeight: BodyConditionEnumProto
overWeight: BodyConditionEnumProto
lessActive: FitnessEnumProto
semiActive: FitnessEnumProto
active: FitnessEnumProto
highlyActive: FitnessEnumProto

class AnalyzeProductsResponse(_message.Message):
    __slots__ = ("analysis",)
    ANALYSIS_FIELD_NUMBER: _ClassVar[int]
    analysis: _containers.RepeatedCompositeFieldContainer[ProductAnalysisProto]
    def __init__(self, analysis: _Optional[_Iterable[_Union[ProductAnalysisProto, _Mapping]]] = ...) -> None: ...

class AnalyzeProductsDogRequest(_message.Message):
    __slots__ = ("dog", "product")
    DOG_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    dog: DogProto
    product: _containers.RepeatedCompositeFieldContainer[ProductProto]
    def __init__(self, dog: _Optional[_Union[DogProto, _Mapping]] = ..., product: _Optional[_Iterable[_Union[ProductProto, _Mapping]]] = ...) -> None: ...

class AnalyzeProductsCatRequest(_message.Message):
    __slots__ = ("cat", "product")
    CAT_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    cat: CatProto
    product: _containers.RepeatedCompositeFieldContainer[ProductProto]
    def __init__(self, cat: _Optional[_Union[CatProto, _Mapping]] = ..., product: _Optional[_Iterable[_Union[ProductProto, _Mapping]]] = ...) -> None: ...

class ProductAnalysisProto(_message.Message):
    __slots__ = ("productId", "score", "badIngredients", "cautionedIngredients", "goodIngredients")
    PRODUCTID_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    BADINGREDIENTS_FIELD_NUMBER: _ClassVar[int]
    CAUTIONEDINGREDIENTS_FIELD_NUMBER: _ClassVar[int]
    GOODINGREDIENTS_FIELD_NUMBER: _ClassVar[int]
    productId: int
    score: int
    badIngredients: _containers.RepeatedScalarFieldContainer[str]
    cautionedIngredients: _containers.RepeatedScalarFieldContainer[str]
    goodIngredients: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, productId: _Optional[int] = ..., score: _Optional[int] = ..., badIngredients: _Optional[_Iterable[str]] = ..., cautionedIngredients: _Optional[_Iterable[str]] = ..., goodIngredients: _Optional[_Iterable[str]] = ...) -> None: ...

class ProductProto(_message.Message):
    __slots__ = ("id", "name", "calories", "ingredients", "avgRating", "guaranteedAnalysis")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CALORIES_FIELD_NUMBER: _ClassVar[int]
    INGREDIENTS_FIELD_NUMBER: _ClassVar[int]
    AVGRATING_FIELD_NUMBER: _ClassVar[int]
    GUARANTEEDANALYSIS_FIELD_NUMBER: _ClassVar[int]
    id: int
    name: str
    calories: int
    ingredients: _containers.RepeatedScalarFieldContainer[str]
    avgRating: int
    guaranteedAnalysis: _containers.RepeatedCompositeFieldContainer[GuaranteedAnalysisProto]
    def __init__(self, id: _Optional[int] = ..., name: _Optional[str] = ..., calories: _Optional[int] = ..., ingredients: _Optional[_Iterable[str]] = ..., avgRating: _Optional[int] = ..., guaranteedAnalysis: _Optional[_Iterable[_Union[GuaranteedAnalysisProto, _Mapping]]] = ...) -> None: ...

class CatProto(_message.Message):
    __slots__ = ("id", "birthDate", "gender", "ingredients", "medicalConditions", "breed", "fitness", "bodyConditionEnum", "weight")
    ID_FIELD_NUMBER: _ClassVar[int]
    BIRTHDATE_FIELD_NUMBER: _ClassVar[int]
    GENDER_FIELD_NUMBER: _ClassVar[int]
    INGREDIENTS_FIELD_NUMBER: _ClassVar[int]
    MEDICALCONDITIONS_FIELD_NUMBER: _ClassVar[int]
    BREED_FIELD_NUMBER: _ClassVar[int]
    FITNESS_FIELD_NUMBER: _ClassVar[int]
    BODYCONDITIONENUM_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    id: int
    birthDate: str
    gender: GenderEnumProto
    ingredients: _containers.RepeatedScalarFieldContainer[str]
    medicalConditions: _containers.RepeatedScalarFieldContainer[str]
    breed: str
    fitness: FitnessEnumProto
    bodyConditionEnum: BodyConditionEnumProto
    weight: int
    def __init__(self, id: _Optional[int] = ..., birthDate: _Optional[str] = ..., gender: _Optional[_Union[GenderEnumProto, str]] = ..., ingredients: _Optional[_Iterable[str]] = ..., medicalConditions: _Optional[_Iterable[str]] = ..., breed: _Optional[str] = ..., fitness: _Optional[_Union[FitnessEnumProto, str]] = ..., bodyConditionEnum: _Optional[_Union[BodyConditionEnumProto, str]] = ..., weight: _Optional[int] = ...) -> None: ...

class DogProto(_message.Message):
    __slots__ = ("id", "birthDate", "gender", "ingredients", "medicalConditions", "breed", "fitness", "bodyConditionEnum", "weight")
    ID_FIELD_NUMBER: _ClassVar[int]
    BIRTHDATE_FIELD_NUMBER: _ClassVar[int]
    GENDER_FIELD_NUMBER: _ClassVar[int]
    INGREDIENTS_FIELD_NUMBER: _ClassVar[int]
    MEDICALCONDITIONS_FIELD_NUMBER: _ClassVar[int]
    BREED_FIELD_NUMBER: _ClassVar[int]
    FITNESS_FIELD_NUMBER: _ClassVar[int]
    BODYCONDITIONENUM_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    id: int
    birthDate: str
    gender: GenderEnumProto
    ingredients: _containers.RepeatedScalarFieldContainer[str]
    medicalConditions: _containers.RepeatedScalarFieldContainer[str]
    breed: str
    fitness: FitnessEnumProto
    bodyConditionEnum: BodyConditionEnumProto
    weight: int
    def __init__(self, id: _Optional[int] = ..., birthDate: _Optional[str] = ..., gender: _Optional[_Union[GenderEnumProto, str]] = ..., ingredients: _Optional[_Iterable[str]] = ..., medicalConditions: _Optional[_Iterable[str]] = ..., breed: _Optional[str] = ..., fitness: _Optional[_Union[FitnessEnumProto, str]] = ..., bodyConditionEnum: _Optional[_Union[BodyConditionEnumProto, str]] = ..., weight: _Optional[int] = ...) -> None: ...

class GuaranteedAnalysisProto(_message.Message):
    __slots__ = ("property", "value")
    PROPERTY_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    property: str
    value: str
    def __init__(self, property: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
