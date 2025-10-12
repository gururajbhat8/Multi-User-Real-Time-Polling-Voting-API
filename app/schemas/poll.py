from pydantic import BaseModel
from typing import List


class OptionCreate(BaseModel):
    text: str


class Option(BaseModel):
    id: int
    text: str
    votes: int


class Poll(BaseModel):
    id: str
    question: str
    options: List[Option]
    owner: str


class PollCreate(BaseModel):
    question: str
    options: List[OptionCreate]


class PollUpdate(BaseModel):
    question: str