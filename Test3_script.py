
import argparse  # Handle command-line arguments
import hashlib   # Generate hash values
import json      # Read and write JSON files
import os        # Work with file paths


# Generate the hash value of a file
def generate_hash(file_path, algorithm):
    hash_object = hashlib.new(algorithm)  # Create a hash object

    with open(file_path, "rb") as file:  # Open the file in binary mode
        while chunk := file.read(4096):  # Read 4096 bytes at a time
            hash_object.update(chunk)  # Update the hash with each block

    return hash_object.hexdigest()  # Return the hash in hexadecimal format


# Load previously saved hashes
def load_hashes(hashes_file):
    if os.path.exists(hashes_file):  # Check if the hashes file exists
        with open(hashes_file, "r") as file:  # Open the file for reading
            return json.load(file)  # Load the saved hashes into a dictionary

    return {}  # Return an empty dictionary if the file does not exist


# Save the hash value to a JSON file
def save_hash(file_path, algorithm, hash_value, hashes_file):
    hashes = load_hashes(hashes_file)  # Load existing hashes

    # Store the algorithm and hash for the selected file
    hashes[file_path] = {
        "algorithm": algorithm,
        "hash": hash_value
    }

    with open(hashes_file, "w") as file:  # Open the file for writing
        json.dump(hashes, file, indent=4)  # Save hashes in JSON format

    print("Hash saved successfully.")


# Compare the current hash with the saved hash
def compare_hash(file_path, hashes_file):
    hashes = load_hashes(hashes_file)  # Load previously saved hashes

    if file_path not in hashes:  # Check if the file has a saved hash
        print("No saved hash found for this file.")
        return  # Exit the function if no hash is found

    saved_hash = hashes[file_path]["hash"]  # Get the saved hash
    algorithm = hashes[file_path]["algorithm"]  # Get the saved algorithm

    # Calculate the current hash using the same algorithm
    current_hash = generate_hash(file_path, algorithm)

    # Display both hash values
    print("Saved hash:  ", saved_hash)
    print("Current hash:", current_hash)

    if current_hash == saved_hash:  # Check if both hashes match
        print("MATCH: File integrity verified.")
    else:
        print("MISMATCH: The file contents have changed.")


# Command-line arguments
def main():

    # Create the command-line argument parser
    parser = argparse.ArgumentParser(
        description="File Hashing and Integrity Verification"
    )

    # Accept the file path from the user
    parser.add_argument(
        "file",
        help="Path to the file"
    )

    # Allow the user to select a hashing algorithm
    parser.add_argument(
        "-a", "--algorithm",
        choices=sorted(
            # Exclude SHAKE algorithms because they require a digest length
            hashlib.algorithms_available - {"shake_128", "shake_256"}
        ),
        default="sha256",  # Use SHA256 if no algorithm is specified
        help="Hashing algorithm (default: sha256)"
    )

    # Option to save the hash
    parser.add_argument(
        "-s", "--save",
        action="store_true",  # Set to True when -s is used
        help="Save the hash value"
    )

    # Option to display the hash
    parser.add_argument(
        "-p", "--print",
        action="store_true",  # Set to True when -p is used
        help="Display the hash value"
    )

    # Option to compare the current and saved hashes
    parser.add_argument(
        "-c", "--compare",
        action="store_true",  # Set to True when -c is used
        help="Compare with a previously saved hash"
    )

    # Allow the user to specify the hashes file name
    parser.add_argument(
        "-o", "--output",
        default="hashes.json",  # Default hashes file
        help="Hashes file (default: hashes.json)"
    )

    args = parser.parse_args()  # Read the command-line arguments

    file_path = os.path.abspath(args.file)  # Get the full file path

    try:  # Handle possible errors during execution

        if args.compare:  # Check if the compare option is selected
            compare_hash(file_path, args.output)
        else:
            # Generate the hash using the selected algorithm
            hash_value = generate_hash(
                file_path, args.algorithm
            )

            # Print the hash if requested or if save is not selected
            if args.print or not args.save:
                print("Algorithm:", args.algorithm)
                print("Hash:", hash_value)

            # Save the hash if the save option is selected
            if args.save:
                save_hash(
                    file_path,
                    args.algorithm,
                    hash_value,
                    args.output
                )

    # Catch file access errors and invalid values
    except (OSError, ValueError) as error:
        print("Error:", error)


# Run main only when the script is executed directly
if __name__ == "__main__":
    main()
