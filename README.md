# CryptoGuard Toolkit

This project is a web-based tool designed to demonstrate the fundamentals of password security, including hashing, verification, and brute-force cracking. It's built with Python and Flask.

## Features

*   **Password Hashing:** Securely hash passwords using the `PBKDF2` algorithm with a salt.
*   **Password Verification:** Verify a plaintext password against a stored hash.
*   **Interactive Web Interface:** A user-friendly web UI to interact with the hashing and verification functionalities.

## How to Use

### Prerequisites

*   Python 3.x
*   pip (Python package installer)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd password-security-toolkit
    ```

2.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

1.  **Start the Flask server:**
    ```bash
    python main.py
    ```

2.  **Open your web browser** and navigate to `http://127.0.0.1:5000`.

### Using the Tool

The web interface is divided into two main sections:

#### 1. Password Hashing

This section allows you to generate a secure hash for a password.

*   **How to use:**
    1.  Enter the password you want to hash into the "Password to Hash" input field.
    2.  Click the "Hash Password" button.
    3.  The tool will display the securely hashed password (in hexadecimal format) below the form. You can copy this hash to use in the verification step.

#### 2. Password Verification

This section allows you to check if a given plaintext password matches a stored hash.

*   **How to use:**
    1.  Paste the hashed password (that you generated in the previous step) into the "Hashed Password" input field.
    2.  Enter the original, plaintext password into the "Password to Verify" input field.
    3.  Click the "Verify Password" button.
    4.  The tool will display a "Verification Result" of `True` if the password matches the hash, and `False` otherwise.
