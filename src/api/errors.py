from fastapi import HTTPException

class ModelNotLoadedError(HTTPException):
    def __init__(self):
        super().__init__(status_code=500, detail="Model not loaded")

class InvalidInputError(HTTPException):
    def __init__(self, message="Invalid input format"):
        super().__init__(status_code=400, detail=message)
