from typing import TypedDict
from schemas import ContractData

class ContractState(TypedDict, total=False):
    contract_text: str
    contract_type: str
    context: str
    result: ContractData
    validation_errors: list[str]