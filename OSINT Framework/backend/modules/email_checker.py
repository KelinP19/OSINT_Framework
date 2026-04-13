import re
import socket
import httpx

async def check_email(email: str):
    result = {"email": email, "is_valid_format": False, "domain": "", "domain_resolves": False, "reputation": None}
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(pattern, email):
        return result
    
    result["is_valid_format"] = True
    domain = email.split("@")[1]
    result["domain"] = domain
    
    try:
        socket.gethostbyname(domain)
        result["domain_resolves"] = True 
    except socket.gaierror:
        result["domain_resolves"] = False
        
    # Check EmailRep.io Profile
    url = f"https://emailrep.io/{email}"
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers={"User-Agent": "People-OSINT-Framework"}, timeout=5.0)
            if response.status_code == 200:
                data = response.json()
                result["reputation"] = {
                    "reputation": data.get("reputation"),
                    "suspicious": data.get("suspicious"),
                    "profiles": data.get("details", {}).get("profiles", []),
                    "deliverable": data.get("details", {}).get("deliverable")
                }
        except Exception:
            pass # Ignore EmailRep failures so we don't crash the main validation
            
    return result
