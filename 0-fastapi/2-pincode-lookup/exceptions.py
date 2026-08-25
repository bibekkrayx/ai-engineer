from fastapi import Request
from fastapi.responses import JSONResponse


class PincodeNotFoundError(Exception):
  def __init__(self, pincode: str):
    self.pincode = pincode
    
class InvalidPincodeError(Exception):
  def __init__(self, pincode: str, reason: str = "Invalid format"):
    self.pincode = pincode
    self.reason = reason
    
# Custom handler
def pincode_not_found_handler(request: Request, exc: PincodeNotFoundError):
  return JSONResponse(
    status_code=404,
    content={
      "error": "pincode_not_found",
      "message": f"No location found of pincode: {exc.pincode}",
      "pincode": exc.pincode
    }
  )
  
def invalid_pincode_error_handler(request: Request, exc: InvalidPincodeError):
  return JSONResponse(
    status_code=400,
    content={
      "error": "invalid_pincode_error_handler",
      "message": f"Pincode {exc.pincode} is invalid {exc.reason}",
      "pincode": exc.pincode
    }
  )