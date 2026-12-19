from pydantic import BaseModel


class Relation(BaseModel):

    subject: str
    predicate: str
    object: str
    source_id: str
    evidence: str


class RelationExtraction(BaseModel):

    relations: list[Relation]