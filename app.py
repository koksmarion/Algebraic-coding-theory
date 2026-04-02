from flask import Flask, request, jsonify

app = Flask(__name__)

# -----------------------------
# Helper Functions
# -----------------------------

def clean_isbn(isbn):
    return isbn.replace("-", "").upper()


def compute_isbn10_check_digit(isbn9):
    total = 0
    for i in range(9):
        total += (i + 1) * int(isbn9[i])
    
    remainder = total % 11
    
    if remainder == 10:
        return 'X'
    else:
        return str(remainder)


def validate_isbn10(isbn):
    isbn = clean_isbn(isbn)
    
    if len(isbn) != 10:
        return False
    
    total = 0
    for i in range(9):
        if not isbn[i].isdigit():
            return False
        total += (i + 1) * int(isbn[i])
    
    check = isbn[9]
    if check == 'X':
        check_value = 10
    elif check.isdigit():
        check_value = int(check)
    else:
        return False
    
    total += 10 * check_value
    
    return total % 11 == 0


def compute_isbn13_check_digit(isbn12):
    total = 0
    for i in range(12):
        digit = int(isbn12[i])
        if i % 2 == 0:
            total += digit
        else:
            total += 3 * digit
    
    remainder = total % 10
    check_digit = (10 - remainder) % 10
    return str(check_digit)


def validate_isbn13(isbn):
    isbn = clean_isbn(isbn)
    
    if len(isbn) != 13 or not isbn.isdigit():
        return False
    
    check_digit = compute_isbn13_check_digit(isbn[:12])
    return isbn[-1] == check_digit


def convert_isbn10_to_isbn13(isbn10):
    isbn10 = clean_isbn(isbn10)
    
    if not validate_isbn10(isbn10):
        return None
    
    core = "978" + isbn10[:9]
    check = compute_isbn13_check_digit(core)
    
    return core + check


# -----------------------------
# API Endpoints
# -----------------------------

@app.route('/isbn10/check-digit', methods=['POST'])
def isbn10_check_digit():
    data = request.json
    
    if 'isbn' not in data:
        return jsonify({"error": "Missing 'isbn' field"}), 400
    
    isbn = clean_isbn(data['isbn'])
    
    if len(isbn) != 9 or not isbn.isdigit():
        return jsonify({"error": "ISBN-10 must be 9 digits (without check digit)"}), 400
    
    check = compute_isbn10_check_digit(isbn)
    
    return jsonify({
        "input": isbn,
        "check_digit": check
    })


@app.route('/isbn10/validate', methods=['POST'])
def isbn10_validate():
    data = request.json
    
    if 'isbn' not in data:
        return jsonify({"error": "Missing 'isbn' field"}), 400
    
    isbn = data['isbn']
    valid = validate_isbn10(isbn)
    
    return jsonify({
        "input": isbn,
        "valid": valid
    })


@app.route('/isbn10/to-isbn13', methods=['POST'])
def isbn10_to_isbn13():
    data = request.json
    
    if 'isbn' not in data:
        return jsonify({"error": "Missing 'isbn' field"}), 400
    
    isbn10 = data['isbn']
    isbn13 = convert_isbn10_to_isbn13(isbn10)
    
    if isbn13 is None:
        return jsonify({
            "input": isbn10,
            "error": "Invalid ISBN-10"
        }), 400
    
    return jsonify({
        "input": isbn10,
        "isbn13": isbn13
    })


@app.route('/isbn13/validate', methods=['POST'])
def isbn13_validate():
    data = request.json
    
    if 'isbn' not in data:
        return jsonify({"error": "Missing 'isbn' field"}), 400
    
    isbn = data['isbn']
    valid = validate_isbn13(isbn)
    
    return jsonify({
        "input": isbn,
        "valid": valid
    })


# -----------------------------
# Run the App
# -----------------------------

if __name__ == '__main__':
    app.run(debug=True)