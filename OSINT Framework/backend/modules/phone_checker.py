import phonenumbers
from phonenumbers import geocoder, carrier, timezone
import httpx
import os

async def check_phone(phone_str: str):
    if not phone_str.startswith("+"):
        phone_str = "+" + phone_str.lstrip("0")

    result = {"phone": phone_str, "is_valid": False, "is_possible": False, "region": None, "carrier": None, "type": None, "timezones": [], "abstract_data": None, "numverify_data": None}
    
    # Offline Phonenumbers Check
    try:
        parsed_number = phonenumbers.parse(phone_str, None)
        result["is_valid"] = phonenumbers.is_valid_number(parsed_number)
        result["is_possible"] = phonenumbers.is_possible_number(parsed_number)
        
        if result["is_valid"]:
            result["region"] = geocoder.description_for_number(parsed_number, "en")
            result["carrier"] = carrier.name_for_number(parsed_number, "en")
            result["timezones"] = list(timezone.time_zones_for_number(parsed_number))
            
            number_type = phonenumbers.number_type(parsed_number)
            if number_type == phonenumbers.PhoneNumberType.MOBILE:
                result["type"] = "Mobile"
            elif number_type == phonenumbers.PhoneNumberType.FIXED_LINE:
                result["type"] = "Fixed-line"
            elif number_type == phonenumbers.PhoneNumberType.VOIP:
                result["type"] = "VOIP"
            else:
                result["type"] = "Other/Unknown"
    except phonenumbers.NumberParseException:
        result["error"] = "Invalid phone number format."

    # Abstract API Online Validation
    api_key = os.getenv("ABSTRACT_API_KEY")
    if api_key and result.get("is_valid"):
        url = f"https://phonevalidation.abstractapi.com/v1/?api_key={api_key}&phone={phone_str}"
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, timeout=5.0)
                if response.status_code == 200:
                    data = response.json()
                    result["abstract_data"] = {
                        "is_valid": data.get("valid"),
                        "location": data.get("location"),
                        "type": data.get("type"),
                        "carrier": data.get("carrier")
                    }
            except Exception:
                pass

    # NumVerify API Online Validation
    numverify_key = os.getenv("NUMVERIFY_API_KEY")
    if numverify_key and result.get("is_valid"):
        url = f"http://apilayer.net/api/validate?access_key={numverify_key}&number={phone_str.replace('+', '')}"
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, timeout=5.0)
                if response.status_code == 200:
                    data = response.json()
                    if data.get("valid"):
                        result["numverify_data"] = {
                            "local_format": data.get("local_format"),
                            "country_name": data.get("country_name"),
                            "location": data.get("location"),
                            "carrier": data.get("carrier"),
                            "line_type": data.get("line_type")
                        }
            except Exception:
                pass

    return result
