#9. Accept a filename from the user and print the extension of the filename.

filename = input("Enter a filename: ")

extension = filename.split(".")[-1]

print("The extension of the file is:", extension)
