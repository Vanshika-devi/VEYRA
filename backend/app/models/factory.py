from dataclasses import dataclass

@dataclass
class FactoryState:
    factory_id:str
    current_load_kw:float
    production_status:str
    active_machines:int
    urgent_order:bool
    available_flexibility_kw:float
    confidence:float