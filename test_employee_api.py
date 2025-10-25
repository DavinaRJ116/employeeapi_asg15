import unittest
import json
from app import app, db, Employee

class EmployeeAPITest(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        app.testing = True
        # Reset DB before each test
        with app.app_context():
            db.drop_all()
            db.create_all()
            # Create a sample employee
            employee = Employee(name="John", role="Lead", salary=80000)
            db.session.add(employee)
            db.session.commit()
            self.employee_id = employee.id

    def test_create_employee(self):
        new_employee = {"name": "Alice", "role": "Developer", "salary": 75000}
        response = self.app.post('/employees/', data=json.dumps(new_employee), content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(data['name'], "Alice")

    def test_get_employee_list(self):
        response = self.app.get('/employees/')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(len(data) >= 1)

    def test_get_employee_by_id(self):
        response = self.app.get(f'/employees/{self.employee_id}/')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['name'], "John")

    def test_update_employee(self):
        updated = {"name": "John", "role": "Senior Lead", "salary": 90000}
        response = self.app.put(f'/employees/{self.employee_id}/', data=json.dumps(updated), content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['role'], "Senior Lead")

    def test_delete_employee(self):
        response = self.app.delete(f'/employees/{self.employee_id}/')
        self.assertEqual(response.status_code, 204)
        get_response = self.app.get(f'/employees/{self.employee_id}/')
        self.assertEqual(get_response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
