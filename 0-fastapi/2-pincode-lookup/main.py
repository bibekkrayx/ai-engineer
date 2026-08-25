from fastapi import FastAPI

from data import pincode_db
from exceptions import (
    InvalidPincodeError,
    PincodeNotFoundError,
    invalid_pincode_error_handler,
    pincode_not_found_handler,
)
from model import BulkRequest, BulkResponse, LocationResponse

app = FastAPI(title="Pincode lookup", docs_url="/docs")

app.add_exception_handler(InvalidPincodeError, invalid_pincode_error_handler)
app.add_exception_handler(PincodeNotFoundError, pincode_not_found_handler)


@app.get("/")
def check():
    return {"message": "OK"}



@app.get("/pincode/bulk", response_model=BulkResponse)
def get_bulk_pincode(request: BulkRequest):
    found = []
    missing = []

    for code in request.pincodes:
        if code in pincode_db:
            found.append(pincode_db[code])
        else:
            missing.append(code)

    # return {
    #     "found": len(found),
    #     "not_found": len(missing),
    #     "results": found,
    #     "missing": missing
    # }

    return BulkResponse(
        found=len(found), not_found=len(missing), results=found, missing=missing
    )
    
    
@app.get("/pincode/{pincode}", response_model=LocationResponse)
def get_pincode(pincode: str):
    if len(pincode) != 5 or not pincode.isdigit():
        raise InvalidPincodeError(pincode)
    if pincode not in pincode_db:
        raise PincodeNotFoundError(pincode)

    return pincode_db[pincode]

