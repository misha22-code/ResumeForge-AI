from pydantic import BaseModel


class AskRequest(BaseModel):
    question: str


class ATSRequest(BaseModel):
    job_role: str


class QARequest(BaseModel):
    job_role: str
