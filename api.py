from fastapi import FastAPI
from pydantic import BaseModel, Field
from evaluator import evaluate
app=FastAPI(title="Reference Evaluation API",version="0.1.0")
class Example(BaseModel):
    id: str
    reference: str=Field(max_length=10000)
    prediction: str=Field(max_length=10000)
    required: list[str]=Field(default_factory=list,max_length=100)
class Batch(BaseModel):
    examples: list[Example]=Field(min_length=1,max_length=500)
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/evaluate")
def run(batch: Batch): return evaluate([x.model_dump() for x in batch.examples])
