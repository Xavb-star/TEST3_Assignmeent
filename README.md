# Python File Hashing and Integrity Verification Tool

## Project Overview

This project is a Python-based command-line tool designed to generate, store, and compare file hash values to verify file integrity.

The tool helps detect unauthorized file modifications by comparing the current hash value of a file against a previously saved hash value.

## Features

- Generate file hashes using supported hashing algorithms.
- Store hash values in a JSON file.
- Compare current file hashes with previously saved hashes.
- Detect file modifications.
- Support command-line arguments using argparse.
- Handle file-related errors and invalid inputs.
- Process files in 4096-byte chunks for efficient memory utilization.

## Technologies Used

- Python 3.8+
- hashlib — Hash generation
- argparse — Command-line argument processing
- json — Hash storage and retrieval
- os — File existence verification

## How It Works

1. The user selects a file and a hashing algorithm.
2. The program reads the file in binary mode.
3. A hash value is generated using the selected algorithm.
4. The generated hash can be saved in a JSON file.
5. During integrity verification, the program generates a new hash and compares it with the stored hash.
6. A matching hash indicates that the file content has not changed, while a different hash indicates that the file has been modified.

## Supported Hashing Algorithms

Examples of algorithms available through Python's hashlib library include:

- MD5
- SHA-1
- SHA-256
- SHA-512

SHA-256 or SHA-512 is recommended for security-related integrity verification.

## Installation

Clone the repository or download the Python script.

Ensure Python 3.8 or later is installed on your computer.

No external Python packages are required because the project uses Python standard libraries.

## Usage

Run the Python script from a terminal or command prompt.

Use the `-h` argument to display the available command-line options and their descriptions.

## Cybersecurity Applications

This tool demonstrates concepts applicable to:

- File Integrity Monitoring (FIM)
- Digital forensics
- Security auditing
- Configuration file monitoring
- File tampering detection
- Backup integrity verification

## Limitations

- The tool detects file modifications but does not prevent them.
- The original hash database must be protected against unauthorized modification.
- The tool performs integrity checks on demand rather than continuously monitoring files.
- Hashing does not provide encryption or confidentiality.

## Reflection

Completing this project was both challenging and rewarding. One of the main challenges was understanding how to combine command-line arguments, file handling, hashing algorithms, and JSON storage into a single functional program. The most rewarding part was seeing how a small modification to a file could produce a different hash value, allowing the program to detect changes. This project helped me apply and extend the Python programming concepts learned throughout the course, particularly functions, exception handling, dictionaries, and the use of Python libraries. It also strengthened my understanding of how Python can be used to automate cybersecurity tasks such as file integrity verification and tampering detection.