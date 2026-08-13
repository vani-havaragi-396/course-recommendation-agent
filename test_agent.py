import json
import os

def test_data_files_exist():
    assert os.path.exists("courses.json"), "courses.json missing"
    assert os.path.exists("student_profiles.json"), "student_profiles.json missing"

def test_courses_format():
    with open("courses.json", "r") as f:
        data = json.load(f)
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]

def test_profiles_format():
    with open("student_profiles.json", "r") as f:
        data = json.load(f)
    assert isinstance(data, list)
    assert len(data) > 0
    assert "target_goal" in data[0]
