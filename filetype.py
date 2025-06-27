import os
from collections import defaultdict

def get_file_extensions_with_counts(directory):
    """
    Recursively traverses a directory and returns a dictionary of file extensions and their counts.

    Args:
        directory (str): The path to the directory to traverse.

    Returns:
        dict: A dictionary where keys are file extensions and values are their counts.
    """
    extension_counts = defaultdict(int)
    for root, _, files in os.walk(directory):
        for file in files:
            _, ext = os.path.splitext(file)
            if ext:  # Avoid adding empty extensions for files without extensions
                extension_counts[ext.lower()] += 1  # Convert to lowercase for consistency
    return extension_counts



if __name__ == '__main__':
    # Replace 'path/to/your/directory' with the actual path you want to scan
    directory_to_scan = 'Files'  
    

    extension_counts = get_file_extensions_with_counts(directory_to_scan)
    print("File extension counts:")
    for ext, count in sorted(extension_counts.items()):
        print(f"{ext}: {count}")