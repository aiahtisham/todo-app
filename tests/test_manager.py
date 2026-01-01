import unittest
from src.todo.manager import TodoManager

class TestTodoManager(unittest.TestCase):
    def setUp(self):
        self.manager = TodoManager()

    def test_add_task(self):
        task = self.manager.add_task("Test task")
        self.assertEqual(task.description, "Test task")
        self.assertEqual(task.id, 1)
        self.assertFalse(task.is_completed)

    def test_list_tasks(self):
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        tasks = self.manager.list_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].description, "Task 1")

    def test_complete_task(self):
        self.manager.add_task("Test")
        success = self.manager.complete_task(1)
        self.assertTrue(success)
        self.assertTrue(self.manager.list_tasks()[0].is_completed)

    def test_update_task(self):
        self.manager.add_task("Old")
        success = self.manager.update_task(1, "New")
        self.assertTrue(success)
        self.assertEqual(self.manager.list_tasks()[0].description, "New")

    def test_delete_task(self):
        self.manager.add_task("To delete")
        success = self.manager.delete_task(1)
        self.assertTrue(success)
        self.assertEqual(len(self.manager.list_tasks()), 0)

    def test_invalid_id(self):
        self.assertFalse(self.manager.complete_task(999))
        self.assertFalse(self.manager.update_task(999, "Fail"))
        self.assertFalse(self.manager.delete_task(999))

if __name__ == "__main__":
    unittest.main()
