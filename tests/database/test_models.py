from sqlmodel import Session, SQLModel, create_engine, select

from student_copilot.core.models import (
    Assignment,
    Course,
    Exam,
    ExamLecture,
    Lecture,
    Semester,
)

sqlite_url = "sqlite:///"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)


SQLModel.metadata.create_all(engine)


def test_models():
    semester = Semester(name="Semester-1")
    course = Course(name="test_course", semester=semester, semester_id=semester.id)
    lecture = Lecture(name="test_lecture", course=course, course_id=course.id)
    exam = Exam(name="test_exam", course=course, course_id=course.id)
    exam.lectures.append(lecture)

    with Session(engine) as session:
        session.add(semester)
        session.add(course)
        session.add(lecture)
        session.add(exam)
        session.commit()

    with Session(engine) as session:
        exam = session.exec(select(Exam)).one()
        assert exam.name == "test_exam"
        assert exam.lectures[0].name == "test_lecture"

        semester = session.exec(select(Semester)).one()
        assert semester.courses[0].name == "test_course"

        course = semester.courses[0]
        assert course.name == "test_course"
        assert course.lectures[0].name == "test_lecture"

        links = session.exec(select(ExamLecture)).all()
        assert len(links) == 1
