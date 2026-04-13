import httpx
import os
import asyncio

async def check_leak_lookup(email: str, client: httpx.AsyncClient):
    api_key = os.getenv("LEAK_LOOKUP_API_KEY")
    if not api_key:
        return []
    
    url = "https://leak-lookup.com/api/search"
    data = {"key": api_key, "type": "email_address", "query": email}
    try:
        response = await client.post(url, data=data, timeout=8.0)
        if response.status_code == 200:
            result = response.json()
            if str(result.get("error")).lower() == "true":
                return []
            
            breaches = []
            message = result.get("message", {})
            if isinstance(message, dict):
                for db_name in message.keys():
                    breaches.append({"Name": db_name, "Source": "Leak-Lookup"})
            return breaches
    except Exception:
        pass
    return []

async def check_proxynova_comb(email: str, client: httpx.AsyncClient):
    url = f"https://api.proxynova.com/comb?query={email}"
    try:
        response = await client.get(url, timeout=8.0)
        if response.status_code == 200:
            result = response.json()
            lines = result.get('lines', [])
            if lines:
                return [{"Name": "COMB (Compilation of Many Breaches)", "Source": "ProxyNova", "Details": f"Found {len(lines)} records in COMB leak."}]
    except Exception:
        pass
    return []

async def check_breaches(email: str):
    async with httpx.AsyncClient(headers={"User-Agent": "Mozilla/5.0"}) as client:
        ll_task = check_leak_lookup(email, client)
        pn_task = check_proxynova_comb(email, client)
        
        results = await asyncio.gather(ll_task, pn_task)
        
        all_breaches = results[0] + results[1]
        
        if not all_breaches:
            # We don't want to error out if they are just clean
            return {"breaches": []}
            
        return {"breaches": all_breaches}
