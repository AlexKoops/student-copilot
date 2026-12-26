import pytest
from pydantic import ValidationError

from student_copilot.ingest.schemas import Assignment, Exam, Lecture, Syllabus


def test_valid_syllabus():
    assignments = [
        Assignment(
            name="test_assignment",
            type="assignment",
            deadline_date=None,
            deadline_time=None,
            estimated_hours=None,
            weight=0.2,
        )
    ]
    Syllabus(course_name="test_course", lectures=[], assignments=assignments, exams=[])


def test_exam_incorrect_weight():
    with pytest.raises(ValidationError, match="weight"):
        Exam(
            name="test_exam",
            exam_date=None,
            exam_time=None,
            type="mix",
            open_book=False,
            weight=40,
            sufficient_required=False,
        )


def test_exam_without_name():
    with pytest.raises(ValidationError, match="name"):
        Exam(
            exam_date=None,
            exam_time=None,
            type="mix",
            open_book=False,
            weight=0.4,
            sufficient_required=False,
        )
