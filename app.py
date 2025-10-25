from flask import Flask, jsonify, request, abort
from models import db, Employee

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///employees.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

# Create a new employee
@app.route('/employees/', methods=['POST'])
def create_employee():
    data = request.get_json()
    if not data.get("name") or not data.get("role") or not data.get("salary"):
        return jsonify({"error": "Missing fields"}), 400
    employee = Employee(name=data['name'], role=data['role'], salary=data['salary'])
    db.session.add(employee)
    db.session.commit()
    return jsonify({"id": employee.id, "name": employee.name}), 201

# List all employees
@app.route('/employees/', methods=['GET'])
def get_employees():
    employees = Employee.query.all()
    return jsonify([{"id": e.id, "name": e.name, "role": e.role, "salary": e.salary} for e in employees])

# Get employee by ID
@app.route('/employees/<int:id>/', methods=['GET'])
def get_employee(id):
    employee = Employee.query.get(id)
    if not employee:
        abort(404)
    return jsonify({"id": employee.id, "name": employee.name, "role": employee.role, "salary": employee.salary})

# Update employee
@app.route('/employees/<int:id>/', methods=['PUT'])
def update_employee(id):
    employee = Employee.query.get(id)
    if not employee:
        abort(404)
    data = request.get_json()
    employee.name = data.get('name', employee.name)
    employee.role = data.get('role', employee.role)
    employee.salary = data.get('salary', employee.salary)
    db.session.commit()
    return jsonify({"id": employee.id, "name": employee.name, "role": employee.role, "salary": employee.salary})

# Delete employee
@app.route('/employees/<int:id>/', methods=['DELETE'])
def delete_employee(id):
    employee = Employee.query.get(id)
    if not employee:
        abort(404)
    db.session.delete(employee)
    db.session.commit()
    return '', 204

if __name__ == '__main__':
    app.run(debug=True)
