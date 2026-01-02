import pickle
from src.models import Library

def inspect_library(filename="saved_library_1000.pkl"):
    print(f"Inspecting library file: {filename}")
    try:
        with open(filename, "rb") as f:
            # Load the entire library object
            library = pickle.load(f)

            if isinstance(library, Library):
                num_primitives = len(library.primitives)
                print(f"Successfully loaded library object.")
                print(f"Number of primitives found: {num_primitives}")

                # Optionally, inspect a few primitives
                for i in range(min(3, num_primitives)):
                    print(f"  Primitive {i}: {library.primitives[i].id}")
            else:
                print("The loaded object is not of the expected Library type.")

    except FileNotFoundError:
        print(f"Error: The file {filename} was not found.")
    except Exception as e:
        print(f"An error occurred while inspecting the library: {e}")

if __name__ == "__main__":
    inspect_library()
