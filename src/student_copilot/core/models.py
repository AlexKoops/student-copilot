import uuid
from datetime import date, time

from sqlmodel import Field, Relationship, SQLModel, create_engine


class ExamLecture(SQLModel, table=True):
    exam_id: uuid.UUID = Field(foreign_key="exam.id", primary_key=True)
    lecture_id: uuid.UUID = Field(foreign_key="lecture.id", primary_key=True)


class Semester(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(index=True)

    courses: list["Course"] = Relationship(back_populates="semester")
    start_date: date | None = None
    end_date: date | None = None


class Course(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str

    semester_id: uuid.UUID = Field(foreign_key="semester.id")
    semester: Semester = Relationship(back_populates="courses")
    lectures: list["Lecture"] = Relationship(back_populates="course")
    assignments: list["Assignment"] = Relationship(back_populates="course")
    exams: list["Exam"] = Relationship(back_populates="course")


class Lecture(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str
    lecture_date: date | None = None
    lecture_time: time | None = None

    course_id: uuid.UUID = Field(foreign_key="course.id")
    course: Course = Relationship(back_populates="lectures")
    exams: list["Exam"] = Relationship(
        back_populates="lectures", link_model=ExamLecture
    )


class Assignment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str
    deadline_date: date | None = None
    deadline_time: time | None = None
    estimated_hours: float | None = None
    weight: float | None = None
    type: str | None = None
    status: str = "not_started"
    confirmed: bool = False

    course_id: uuid.UUID = Field(foreign_key="course.id")
    course: Course = Relationship(back_populates="assignments")


class Exam(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str
    exam_date: date | None = None
    exam_time: time | None = None
    weight: float | None = None
    open_book: bool | None = None
    type: str | None = None
    sufficient_required: bool | None = None
    confirmed: bool = False

    course_id: uuid.UUID = Field(foreign_key="course.id")
    course: Course = Relationship(back_populates="exams")
    lectures: list["Lecture"] = Relationship(
        back_populates="exams", link_model=ExamLecture
    )


if __name__ == "__main__":
    sqlite_file_name = "database.db"
    sqlite_url = f"sqlite:///{sqlite_file_name}"

    connect_args = {"check_same_thread": False}
    engine = create_engine(sqlite_url, echo=True, connect_args=connect_args)

    def create_db_and_tables():
        SQLModel.metadata.create_all(engine)

    create_db_and_tables()
