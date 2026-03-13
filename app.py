from flask import Flask, jsonify, request
from students import students
from sorter import merge_sort

app = Flask(__name__)


@app.route('/students')
def get_students():
    return jsonify(students)


@app.route('/students/sort')
def sort_students():
    sort_type = request.args.get('by')

    if sort_type not in ['grade', 'gpa', 'major']:
        return jsonify({"message": "Choose grade, gpa, or major"}), 400

    sorted_data = merge_sort(students, sort_type)

    return jsonify(sorted_data)


if __name__ == '__main__':
    app.run(debug=True)
