import re
import ipaddress
import socket
from urllib.parse import urlparse
from  pathlib import Path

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
            return False
    exceed_length = len(text) > settings.INPUT_TEXT_MAX_CHARS
    if exceed_length:
            return False

    too_short = len(text) < settings.INPUT_TEXT_MIN_CHARS
    if too_short:
            return False
    return True


def is_safe_url(url: str, settings:object) -> bool:
    parsed = urlparse(url)

    # 1. Allow only standard web schemes
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        return False

    if not settings.LINK_BLOCK_PRIVATE_IPS:
        return True

    try:
        # 2. Resolve hostname to all associated IPv4/IPv6 addresses
        addr_info = socket.getaddrinfo(parsed.hostname, None)
    except socket.gaierror:
        # Could not resolve domain
        return False

    for entry in addr_info:
        ip_str = entry[4][0]
        ip = ipaddress.ip_address(ip_str)

        # 3. Block private, loopback, link-local, multicast, or reserved IPs
        if (
            ip.is_private
            or ip.is_loopback
            or ip.is_link_local
            or ip.is_multicast
            or ip.is_reserved
            or ip.is_unspecified
        ):
            return False

    return True



def is_allowed_audio( filename: str , size_bytes: int
                     , settings:object) :
    
    if not filename or not filename.strip():
        return False

    ext = Path(filename).suffix.lower().lstrip(".")
    normalized_exts = [e.strip().lower().lstrip(".") for e in settings.audio_extensions if e.strip()]

    if not ext or ext not in normalized_exts:
        return False
    
    if size_bytes is None or size_bytes <= 0:
        return False

    max_bytes = settings.AUDIO_MAX_SIZE_MB * 1024 * 1024
    if size_bytes > max_bytes:
        return False

    return True