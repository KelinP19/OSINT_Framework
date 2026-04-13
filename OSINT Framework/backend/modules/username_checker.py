import httpx
import asyncio

# Popular sites to check for username (status 200 = found, usually)
SITES = {
    "GitHub": "https://github.com/{}",
    "Twitter": "https://twitter.com/{}",
    "Instagram": "https://www.instagram.com/{}/",
    "Reddit": "https://www.reddit.com/user/{}",
    "Pinterest": "https://www.pinterest.com/{}/",
    "Tumblr": "https://{}.tumblr.com/",
    "SoundCloud": "https://soundcloud.com/{}",
    "Medium": "https://medium.com/@{}",
    "Vimeo": "https://vimeo.com/{}",
    "Twitch": "https://www.twitch.tv/{}",
    "GitLab": "https://gitlab.com/{}",
    "TikTok": "https://www.tiktok.com/@{}",
    "Patreon": "https://www.patreon.com/{}",
    "DeviantArt": "https://www.deviantart.com/{}",
    "Figma": "https://www.figma.com/@{}",
    "CodePen": "https://codepen.io/{}",
    "Dribbble": "https://dribbble.com/{}",
    "Behance": "https://www.behance.net/{}",
    "Linktree": "https://linktr.ee/{}",
    "HackerOne": "https://hackerone.com/{}",
    "Bugcrowd": "https://bugcrowd.com/{}",
    "HackTheBox": "https://app.hackthebox.com/users/{}",
    "TryHackMe": "https://tryhackme.com/p/{}",
    "Steam": "https://steamcommunity.com/id/{}",
    "Roblox": "https://www.roblox.com/user.aspx?username={}",
    "Spotify": "https://open.spotify.com/user/{}",
    "Keybase": "https://keybase.io/{}",
    "Fiverr": "https://www.fiverr.com/{}",
    "Flickr": "https://www.flickr.com/people/{}/",
    "VK": "https://vk.com/{}",
    "BitBucket": "https://bitbucket.org/{}/"
}

async def check_site(client: httpx.AsyncClient, name: str, url_template: str, username: str):
    url = url_template.format(username)
    try:
        response = await client.get(url, timeout=5.0, follow_redirects=True)
        # Note: some sites return 200 for missing pages, but for a basic tool this works.
        if response.status_code == 200:
            return {"site": name, "url": url, "found": True}
        return {"site": name, "url": url, "found": False}
    except Exception:
        return {"site": name, "url": url, "found": False, "error": True}

async def search_username(username: str):
    results = []
    async with httpx.AsyncClient(headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}) as client:
        tasks = [check_site(client, name, url_default, username) for name, url_default in SITES.items()]
        results = await asyncio.gather(*tasks)
    return results
