from datetime import date, time
from typing import Literal

from pydantic import BaseModel, Field


class Assignment(BaseModel):
    """
    Assignment is something that has to be handed in before a given time
    """

    name: str
    type: Literal["assignment", "project", "quiz"] | None
    deadline_date: date | None
    deadline_time: time | None
    estimated_hours: float | None = Field(ge=0, le=200)
    weight: float | None = Field(ge=0.0, le=1.0, description="0.0 is 0%, 1.0 is 100%")


class Exam(BaseModel):
    """
    Exam model only counts for exams and quizes that need to be done at a set time.
    So not before a time, AT a given time
    """

    name: str
    exam_date: date | None
    exam_time: time | None
    type: Literal["mc", "open", "mix"] | None
    open_book: bool | None
    weight: float | None = Field(ge=0.0, le=1.0, description="0.0 is 0%, 1.0 is 100%")
    sufficient_required: bool | None = Field(
        description="true means 5.5 is required to pass course"
    )


class Lecture(BaseModel):
    name: str
    lecture_date: date | None
    lecture_time: time | None


class Syllabus(BaseModel):
    """
    Full syllabus model, holds all important course info.
    """

    course_name: str
    lectures: list[Lecture]
    assignments: list[Assignment]
    exams: list[Exam]
