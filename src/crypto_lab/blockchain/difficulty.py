def validate_difficulty(difficulty: int) -> None:
    if type(difficulty) is not int:
        raise TypeError("Difficulty must be an integer.")
    if not 0 <= difficulty <= 4:
        raise ValueError("Difficulty must be between 0 and 4.")
