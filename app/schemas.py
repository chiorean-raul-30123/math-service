from pydantic import BaseModel

class OperationRequest(BaseModel):
    operation: str
    input: dict

class OperationResponse(BaseModel):
    result: float
