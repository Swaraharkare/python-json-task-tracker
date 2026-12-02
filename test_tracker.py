import pytest
from tracker import TaskManager, TaskNotFoundError


@pytest.fixture
def manager(tmp_path):
    # Uses a temporary file so tests don't overwrite real data
    test_file = tmp_path / "test_tasks.json"
    return TaskManager(filename=str(test_file))


def test_add_valid_task(manager):
    task = manager.add_task("Fix login bug", "High")
    assert task.task_id == 1
    assert task.status == "Pending"


def test_invalid_priority(manager):
    with pytest.raises(ValueError):
        manager.add_task("Write tests", "Urgent")


def test_complete_task(manager):
    manager.add_task("Review PR", "Medium")
    manager.complete_task(1)
    assert len(manager.get_pending_tasks()) == 0


def test_complete_nonexistent_task(manager):
    with pytest.raises(TaskNotFoundError):
        manager.complete_task(99)
