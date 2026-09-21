from fastapi import FastAPI, HTTPException

from app.models.factory import FactoryState
from app.schemas.factory import FactoryStateResponse, FactoryStateInput
from app.services.factory_service import (
    save_factory_state,
    get_factory_state,
)


app = FastAPI(title="VEYRA API")


@app.get("/")
def home():
    return {
        "status": "ok",
        "location": "home"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "project": "VEYRA"
    }


@app.post("/factory", response_model=FactoryStateResponse)
def update_factory_state(factory_input: FactoryStateInput):

    factory = FactoryState(
        factory_id=factory_input.factory_id,
        current_load_kw=factory_input.current_load_kw,
        production_status=factory_input.production_status,
        active_machines=factory_input.active_machines,
        urgent_order=factory_input.urgent_order,
        available_flexibility_kw=0,
        confidence=0
    )

    return save_factory_state(factory)


@app.get("/factory/{factory_id}", response_model=FactoryStateResponse)
def get_factory(factory_id: str):

    factory = get_factory_state(factory_id)

    if factory is None:
        raise HTTPException(
            status_code=404,
            detail="Factory not found"
        )

    return factory