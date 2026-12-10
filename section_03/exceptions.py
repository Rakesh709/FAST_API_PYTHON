from fastapi.responses import JSONResponse
from fastapi import Request

class PinCodeNotFoundError(Exception):
    def __init__(self, pincode:str):
        self.pincode=pincode


class InvalidPinCodeError(Exception):
    def __init__(self, pincode: str, reason:str = "Invalid formate"):
        self.pincode =pincode
        self.reason = reason


#custome handler 

async def pincode_not_found_handler(request: Request,exc:PinCodeNotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            "error":"pincode_not_found",
            "message":f"No location for pincode: {exc.pincode}",
            "pincode":exc.pincode

        }
    )

async def invalid_pincode_handler(request: Request,exc:InvalidPinCodeError):
    return JSONResponse(
        status_code=400,
        content={
            "error":"Invalid pincode",
            "message":f"pincode: {exc.pincode} is invalid: {exc.reason}",
            "pincode":exc.pincode

        }
    )