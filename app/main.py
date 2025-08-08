from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import database, models, schemas, operations
import json

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # adresa frontendului
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
database.Base.metadata.create_all(bind=database.engine)
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/calculate", response_model=schemas.OperationResponse)
def calculate(req: schemas.OperationRequest, db: Session = Depends(get_db)):
    try:
        if req.operation == "pow":
            result = operations.do_pow(req.input["base"], req.input["exp"])
        elif req.operation == "fact":
            result = operations.do_fact(req.input["n"])
        elif req.operation == "fib":
            result = operations.do_fib(req.input["n"])
        else:
            raise HTTPException(status_code=400, detail="Invalid operation")

        db_op = models.Operation(
            operation=req.operation,
            input=json.dumps(req.input),
            result=result
        )
        db.add(db_op)
        db.commit()

        return schemas.OperationResponse(result=result)

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


## uvicorn app.main:app --reload