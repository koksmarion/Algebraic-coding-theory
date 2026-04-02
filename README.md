# 📚 ISBN Validation & Conversion API


* **Name:** Marion Koki
* **Admission Number:** SCT-254-060/2023

---

## 📌 Project Overview

This project implements a **Flask-based REST API** for working with ISBN numbers. The API supports validation, check digit computation, and conversion between ISBN-10 and ISBN-13 formats.

It demonstrates understanding of:

* Algorithm design (ISBN validation rules)
* API design and JSON communication

---

## 🚀 Features

The API provides the following functionalities:

1. ✅ Compute ISBN-10 check digit
2. ✅ Validate ISBN-10
3. ✅ Convert ISBN-10 to ISBN-13
4. ✅ Validate ISBN-13

---

## 🛠️ Technologies Used

* Python 3
* Flask
* JSON (for API communication)

---

## ⚙️ Installation & Setup

### 1. Clone or Download the Project

```bash
git clone <your-repo-link>
cd <project-folder>
```

### 2. Install Dependencies

```bash
pip install flask
```

### 3. Run the Application

```bash
python app.py
```

The server will start at:

```
http://127.0.0.1:5000/
```

---

## 📡 API Endpoints

### 1. Compute ISBN-10 Check Digit

**Endpoint:**

```
POST /isbn10/check-digit
```

**Request Body:**

```json
{
  "isbn": "030640615"
}
```

**Response:**

```json
{
  "input": "030640615",
  "check_digit": "2"
}
```

---

### 2. Validate ISBN-10

**Endpoint:**

```
POST /isbn10/validate
```

**Request Body:**

```json
{
  "isbn": "0306406152"
}
```

**Response:**

```json
{
  "input": "0306406152",
  "valid": true
}
```

---

### 3. Convert ISBN-10 to ISBN-13

**Endpoint:**

```
POST /isbn10/to-isbn13
```

**Request Body:**

```json
{
  "isbn": "0306406152"
}
```

**Response:**

```json
{
  "input": "0306406152",
  "isbn13": "9780306406157"
}
```

---

### 4. Validate ISBN-13

**Endpoint:**

```
POST /isbn13/validate
```

**Request Body:**

```json
{
  "isbn": "9780306406157"
}
```

**Response:**

```json
{
  "input": "9780306406157",
  "valid": true
}
```

---

## ⚠️ Error Handling

The API returns meaningful error messages for invalid inputs.

**Example:**

```json
{
  "error": "Missing 'isbn' field"
}
```

---

## 🧠 Key Implementation Details

* ISBN inputs are cleaned by removing hyphens and converting to uppercase
* ISBN-10 supports `"X"` as a check digit (value = 10)
* Validation follows official mathematical rules:

  * ISBN-10 uses modulo 11
  * ISBN-13 uses weighted modulo 10
* Invalid inputs are handled gracefully with proper HTTP status codes

---

## 📖 Reflection

The manual validation process in Part A helped in understanding the logic behind ISBN verification, especially how weighted sums and modulo operations determine validity.

This understanding made it easier to:

* Translate the logic into Python functions
* Design accurate validation checks
* Test edge cases such as handling `"X"` in ISBN-10

---

## ✅ Conclusion

This project successfully demonstrates how theoretical concepts (ISBN validation rules) can be implemented into a working API. It also highlights practical backend development skills using Flask.

---
