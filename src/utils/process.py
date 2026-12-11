import re
import ipaddress
import socket
from urllib.parse import urlparse
from  pathlib import Path
import httpx
from bs4 import BeautifulSoup


def normalize_text(text: str):
    cleaned_raw = text.replace("\x00", "")
    
    normalized = re.sub(
                r"[ \t]+",
                " ",
                cleaned_raw.replace("\r\n", "\n").replace("\r", "\n"),
            ).strip()
    normalized = re.sub(r"\n{3,}", "\n\n", normalized)
    
    return normalized


def has_meaningful_chars(text:str,settings:object):

    is_find = re.search(r"[0-9A-Za-z\u0600-\u06FF]", text)
    if not is_find:
            return False,"This is not a valid text (no meaningful characters found)."
    
    exceed_length = len(text) > settings.INPUT_TEXT_MAX_CHARS

    if exceed_length:
            return False, f"Text exceeds maximum length ({settings.INPUT_TEXT_MAX_CHARS} characters)."

    too_short = len(text) < settings.INPUT_TEXT_MIN_CHARS
    if too_short:
            return False, f"Text is too short (minimum {settings.INPUT_TEXT_MIN_CHARS} characters)."
    return True, None


def is_allowed_audio( filename: str , size_bytes: int
                     , settings:object) :
    
    if not filename:
            return False, "Audio filename is missing."

    ext = Path(filename).suffix.lower()
    print(ext)
    allowed_exts = settings.audio_extensions
    print(allowed_exts)
    
    if ext not in allowed_exts:
        return False, f"Unsupported audio extension: {ext}"

    max_bytes = settings.AUDIO_MAX_SIZE_MB * 1024 * 1024

    if size_bytes <= 0 or size_bytes > max_bytes:
        return False, "Audio file size is invalid or exceeds limit."

    return True, None



# --- 2. SSRF Check + Link Fetching ---
def is_safe_url(url: str, block_private_ips: bool = True) -> tuple[bool, str | None]:

    parsed = urlparse(url.strip())
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        return False, "Invalid URL scheme or hostname."

    if not block_private_ips:
        return True, None

    hostname = parsed.hostname.lower()
    if hostname in {"localhost", "127.0.0.1", "::1", "0.0.0.0"}:
        return False, "Localhost URLs are blocked."

    try:
        ip = ipaddress.ip_address(socket.gethostbyname(hostname))
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            return False, "Private or internal IP addresses are blocked."
    except socket.gaierror:
        return False, "Could not resolve hostname."

    return True, None


async def fetch_link_text(url: str, timeout_sec: int = 10, max_raw_chars: int = 15000) -> str:
    headers = {"User-Agent": "PostCraft-Bot/1.0"}
    async with httpx.AsyncClient(timeout=timeout_sec, follow_redirects=True) as client:
        response = await client.get(url, headers=headers)
        response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    text = soup.get_text(separator="\n")
    cleaned = re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+", " ", text)).strip()
    return cleaned[:max_raw_chars]


