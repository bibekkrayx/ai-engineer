from pydantic import BaseModel, field_validator


class PincodeRequest(BaseModel):
  pincode: str
  
  @field_validator("pincode")
  @classmethod
  def validate_pincode(cls, value):
    if len(value) != 5 or not value.isdigit():
      raise ValueError("Pincode must of 5 digit")
    return value
  

class LocationResponse(BaseModel):
  pincode: str
  city: str
  proviance: str
  zone: str
  
class BulkRequest(BaseModel):
  pincodes: list[str]
  
  @field_validator("pincodes")
  @classmethod
  def validate_pincode(cls, values):
    if len(values) == 0:
      raise ValueError("At least one pincode is required")
    if len(values) > 20:
      raise ValueError("Maximum 20 pincodes allowed per request")
    
    for code in values:
      if len(code) != 5 or not code.isdigit():
        raise ValueError("Pincode must of 5 digit")
    return values
  
class BulkResponse(BaseModel):
  status: str = "success"
  found: int
  not_found: int
  results: list[LocationResponse]
  missing: list[str]
