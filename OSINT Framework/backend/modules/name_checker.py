async def check_name(name: str):
    name_encoded = name.replace(" ", "+")
    return {
        "name": name,
        "dorks": [
            {
                "description": "General Exact Match",
                "url": f"https://www.google.com/search?q=%22{name_encoded}%22"
            },
            {
                "description": "LinkedIn Profile Search",
                "url": f"https://www.google.com/search?q=site:linkedin.com+inurl:in+%22{name_encoded}%22"
            },
            {
                "description": "Documents (PDF, DOC)",
                "url": f"https://www.google.com/search?q=ext:pdf+OR+ext:doc+OR+ext:docx+%22{name_encoded}%22"
            },
            {
                "description": "News Articles",
                "url": f"https://www.google.com/search?tbm=nws&q=%22{name_encoded}%22"
            }
        ]
    }
