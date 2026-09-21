# Temporarily storing the data

from app.models.factory import FactoryState


factory_states: dict[str, FactoryState] = {}


def save_factory_state(factory: FactoryState) -> FactoryState:
    factory_states[factory.factory_id] = factory
    return factory


def get_factory_state(factory_id: str) -> FactoryState | None:
    return factory_states.get(factory_id)