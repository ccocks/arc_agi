import pickle
import os
from tqdm import tqdm
from concurrent.futures import ProcessPoolExecutor, as_completed

from src.data import training_challenges
from src.logic import can_library_solve_challenge_sync
from src.models import Library

def load_library(filename="saved_library_1000.pkl"):
    """Loads a pickled program library from the specified file."""
    print(f"Loading library from {filename}...")
    if os.path.exists(filename):
        with open(filename, "rb") as f:
            lib = pickle.load(f)
            print("Library loaded successfully.")
            return lib
    else:
        print(f"Error: Library file not found at {filename}.")
        return None

def evaluate_challenge_worker(library, challenge):
    """Wrapper function to be executed by each worker process."""
    return can_library_solve_challenge_sync(library, challenge)

def main() -> None:
    """
    Evaluates the performance of a saved program library against the ARC training dataset.
    """
    print("Evaluation script started.")

    library = load_library()
    if not library:
        return

    print(f"Library contains {len(library.primitives)} primitives.")

    print("Accessing training challenges...")
    challenges = training_challenges
    challenge_ids = list(challenges.keys())
    total_challenges = len(challenge_ids)
    print(f"Found {total_challenges} training challenges.")

    solved_count = 0

    print("\nStarting parallel evaluation...")

    with ProcessPoolExecutor() as executor:
        # Create a dictionary to map futures to challenge IDs
        futures = {executor.submit(evaluate_challenge_worker, library, challenges[cid]): cid for cid in challenge_ids}

        # Use tqdm to create a progress bar
        for future in tqdm(as_completed(futures), total=total_challenges, desc="Evaluating Challenges"):
            try:
                if future.result():
                    solved_count += 1
            except Exception as e:
                challenge_id = futures[future]
                print(f"Error evaluating challenge {challenge_id}: {e}")

    accuracy = (solved_count / total_challenges) * 100 if total_challenges > 0 else 0

    print("\n" + "="*30)
    print("Evaluation Complete")
    print("="*30)
    print(f" Challenges Solved: {solved_count} / {total_challenges}")
    print(f"        Accuracy: {accuracy:.2f}%")
    print("="*30)


if __name__ == "__main__":
    main()
