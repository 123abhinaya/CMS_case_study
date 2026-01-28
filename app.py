from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

contents = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/content', methods=['GET'])
def get_all():
    return jsonify(contents)

@app.route('/api/content', methods=['POST'])
def add_content():
    contents.append(request.json)
    return jsonify({"message": "Added"})

@app.route('/api/content/<int:id>', methods=['PUT'])
def update_content(id):
    data = request.json
    for c in contents:
        if c['id'] == id:
            c.update(data)
            return jsonify({"message": "Updated"})
    return jsonify({"error": "Not found"})

@app.route('/api/content/<int:id>', methods=['DELETE'])
def delete_content(id):
    global contents
    contents = [c for c in contents if c['id'] != id]
    return jsonify({"message": "Deleted"})

if __name__ == "__main__":
    app.run(debug=True)
