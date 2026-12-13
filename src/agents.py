from langchain.chat_models import init_chat_model
from schemas import ClassificationResult, ContractData
from prompts import CLASSIFIER_PROMPT, EXTRACTION_PROMPT

llm = init_chat_model(
    model='gpt-oss:20b-cloud',
    api_key='',
    base_url='https://ollama.com/v1',
)

async def classify_contract(text: str) -> str:
    classifier = llm.with_structured_output(ClassificationResult)
    result = await classifer.ainvoke([
        ('system', CLASSIFIER_PROMPT),
        ('human', text),
    ])

    return result.contract_type

def commercial_context() -> str:
    return """
    Focus on commercial contract terminology:

    Purchase Price, Unit Price, Payment Terms,
    Delivery Terms, Purchase Order, Quantity,
    Minimum Order Quantity, Discounts,
    Late Payment, Liquidated Damages.
    """


def service_context() -> str:
    return """
    Focus on service contract terminology:

    Scope of Services, Service Fees, SLA,
    Service Level, Deliverables, Milestones,
    Maintenance Period, Support Period,
    Service Commencement, Performance Obligations.
    """


def other_context() -> str:
    return """
    Identify the terminology and definitions
    specific to this contract.

    Do not assume it follows commercial or service
    contract conventions.
    """


async def extract_contract(text: str, contract_type: str, context: str) -> ContractData:
    extractor = llm.with_structured_output(ContractData)
    prompt = EXTRACTION_PROMPT.format(
        contract_type = contract_type,
        context = context,
    )
    result = await extractor.ainvoke([
        ('system', prompt),
        ('human', text),
    ])

    return result 