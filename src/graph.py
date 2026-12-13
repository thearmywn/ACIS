from langgraph.graph import START, END, StateGraph
from state import ContractState
from agents import (
    classify_contract,
    commercial_context,
    service_context,
    other_context,
    extract_contract
)

async def classification_node(state: ContractState) -> dict:
    contract_type = await classify_contract(
        state['contract_text']
    )

    return {'contract_type': contract_type}

def route_contract(state: ContractState) -> str:
    return state['contract_type']

def commercial_node(state: ContractState) -> dict:
    return {'context': commercial_context()}

def service_node(state: ContractState) -> dict:
    return {'context': service_context()}

def other_node(state: ContractState) -> dict:
    return {'context': other_context()}



async def extraction_node(state: ContractState) -> dict:
    result = await extract_contract(
        text = state['contract_text'],
        contract_type = state['contract_type'],
        context = state['context'],
    )
    return {'result': result}

def normalize_text(text: str) -> str:
    return ' '.join(text.split()).casefold()

def validate_result(result, contract_text: str) -> tuple:
    normalized_contract = normalize_text(contract_text)
    errors = []
    updates = {}
    
    for field_name in ('parties','start_date','end_date','term','amount','currency','termination'):
        field = getattr(result, field_name)
        
        if field.value is None:
            continue 
        evidence = field.evidence
        
        if not evidence or normalize_text(evidence) not in normalized_contract:
            updates[field_name] = field.model_copy(update={'value': None})
            errors.append(f'Invalid or missing evidence: {field_name}')
        
        custom_fields = {}
        
        for name, field in result.custom_fields.items():
            if field.value is None:
                custom_fields[name] = field
                continue
            
            evidence = field.evidence

            if not evidence or normalize_text(evidence) not in normalized_contract:
                custom_fields[name] = field.model_copy(update={'value': None})
                errors.append(f'Invalid or missing evidence: custom_fields.{name}')
            else:
                custom_fields[name] = field
        
        updates['custom_fields'] = custom_fields

        validate_result = result.model_copy(update = updates)

        return validate_result, errors

def validation_node(state: ContractState) -> dict:
    result, errors = validate_result(
        state['result'],
        state['contract_text'],
    )
    return {
        'result': result,
        'validation_errors': errors,
    }


workflow = StateGraph(ContractState)

workflow.add_node('classify', classification_node)
workflow.add_node('commercial', commercial_node)
workflow.add_node('service', service_node)
workflow.add_node('other', other_node)
workflow.add_node('extract', extraction_node)
workflow.add_node('validate', validation_node)

workflow.add_edge(START, 'classify')

workflow.add_conditional_edges(
    'classify',
    route_contract,
    {
        'commercial': 'commercial',
        'service': 'service',
        'other': 'other',
    }
)

workflow.add_edge('commercial', 'extract')
workflow.add_edge('service', 'extract')
workflow.add_edge('other', 'extract')

workflow.add_edge('extract', 'validate')
workflow.add_edge('validate', END)

contract_graph = workflow.compile()

async def run_contract(text: str) -> dict:
    return await contract_graph.ainvoke({
        'contract_text': text,
        'validation_errors': [],
    })