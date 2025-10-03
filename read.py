def modify_file_content(input_file, output_file):
    try:
        # Open the input file and read content
        with open(input_file, "r") as infile:
            content = infile.read()

        # Modify the content (example: make all text uppercase)
        modified_content = content.upper()

        # Write the modified content to the output file
        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f"File '{input_file}' was successfully read and modified version saved to '{output_file}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied when accessing '{input_file}' or '{output_file}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Main program
if __name__ == "__main__":
    input_file = input("Enter the filename to read: ")
    output_file = input("Enter the filename to save modified content: ")

    modify_file_content(input_file, output_file)
