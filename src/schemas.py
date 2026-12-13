from datetime import date
from decimal import Decimal 
from typing import Generic, Literal, TypeVar
from pydantic import BaseModel, Field 

T = TypeVar('T')

class ExtractedField(BaseModel, Generic[T]):
    value: T | None = None
    evidence: str | None = None

class ClassificationResult(BaseModel):
    contract_type: Literal['commercial', 'service', 'other']


class ContractData(BaseModel):
    contract_type: Literal['commercial', 'service', 'other']

    parties: ExtractedField[list[str]] = Field(
        default_factory = ExtractedField
    )
    start_date: ExtractedField[date] = Field(
        default_factory = ExtractedField
    )
    end_date: ExtractedField[date] = Field(
        default_factory = ExtractedField
    )
    term: ExtractedField[str] = Field(
        default_factory = ExtractedField
    )
    amount: ExtractedField[Decimal] = Field(
        default_factory = ExtractedField
    )
    currency: ExtractedField[str] = Field(
        default_factory = ExtractedField
    )
    termination: ExtractedField[str] = Field(
        default_factory = ExtractedField
    )

    custom_fields: dict[str, ExtractedField[str]] = Field(
        default_factory = dict
    )