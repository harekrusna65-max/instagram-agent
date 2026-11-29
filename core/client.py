"""
Core Instagram Client Wrapper
Handles authentication, SSL certificate configuration, and anti-ban safe pacing.
"""

import os
import sys
import ssl
import json
import time
import random
import certifi
from pathlib import Path
from typing import Optional, Dict, Any, List
from instagrapi import Client
from instagrapi.types import UserShort, Media

# Monkey-patch moviepy.VideoFileClip if moviepy is installed
try:
    import moviepy
    import moviepy.editor
    if not hasattr(moviepy, "VideoFileClip"):
        moviepy.VideoFileClip = moviepy.editor.VideoFileClip
except Exception:
    pass

# Ensure UTF-8 console output on Windows
if sys.platform.startswith("win"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = Path(__file__).resolve().parent.parent
SESSION_FILE = BASE_DIR / "instagrapi_session.json"
RAW_SESSION_FILE = BASE_DIR / "session.json"
CA_FILE = BASE_DIR / "cacert_win.pem"


def get_ca_bundle_path() -> str:
    """Ensure CA bundle exists for SSL verification across Windows and Linux."""
    # On Linux (Docker / Render), standard certifi or system CA works out of the box
    if not sys.platform.startswith("win"):
        ca_path = certifi.where()
        os.environ["CURL_CA_BUNDLE"] = ca_path
        os.environ["SSL_CERT_FILE"] = ca_path
        os.environ["REQUESTS_CA_BUNDLE"] = ca_path
        return ca_path

    # On Windows, extract Windows Root CA store if not already present
    if not CA_FILE.exists():
        if hasattr(ssl, "enum_certificates"):
            try:
                certs = ssl.enum_certificates("ROOT") + ssl.enum_certificates("CA")
                with open(CA_FILE, "w", encoding="utf-8") as f:
                    with open(certifi.where(), "r", encoding="utf-8") as cf:
                        f.write(cf.read())
                    f.write("\n")
                    for cert, encoding, trust in certs:
                        if encoding == "x509_asn":
                            f.write(ssl.DER_cert_to_PEM_cert(cert) + "\n")
            except Exception:
                return certifi.where()
        else:
            return certifi.where()
    
    ca_path = str(CA_FILE.resolve())
    os.environ["CURL_CA_BUNDLE"] = ca_path
    os.environ["SSL_CERT_FILE"] = ca_path
    os.environ["REQUESTS_CA_BUNDLE"] = ca_path
    return ca_path


class InstagramAgentClient:
    def __init__(self):
        self.ca_path = get_ca_bundle_path()
        self.cl = Client()
        self._configure_ssl()
        self.user_id: Optional[str] = None
        self.username: Optional[str] = None

    def _configure_ssl(self):
        """Configure SSL verification on internal adapters."""
        for adapter in list(self.cl.private.adapters.values()) + list(self.cl.public.adapters.values()):
            if hasattr(adapter, "client") and hasattr(adapter.client, "verify"):
                adapter.client.verify = self.ca_path

    def _safe_delay(self, min_sec: float = 1.5, max_sec: float = 3.5):
        """Simulate human-like behavior between actions."""
        time.sleep(random.uniform(min_sec, max_sec))

    def authenticate(self) -> bool:
        """Authenticate using stored session or environment variable."""
        # Restore session from environment variable if on cloud (Render / Docker)
        import base64
        env_b64 = os.getenv("IG_SESSION_B64")
        if env_b64 and not SESSION_FILE.exists():
            try:
                decoded = base64.b64decode(env_b64)
                with open(SESSION_FILE, "wb") as f:
                    f.write(decoded)
                print("[✓] Restored session from IG_SESSION_B64 environment variable.")
            except Exception as e:
                print(f"[!] Failed to decode IG_SESSION_B64: {e}")

        if SESSION_FILE.exists():
            try:
                self.cl.load_settings(str(SESSION_FILE))
                self._configure_ssl()
                account = self.cl.account_info()
                self.user_id = str(self.cl.user_id)
                self.username = account.username
                return True
            except Exception as e:
                print(f"[!] Saved instagrapi_session failed: {e}. Trying raw session.json...")

        if RAW_SESSION_FILE.exists():
            try:
                with open(RAW_SESSION_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                sessionid = data.get("sessionid")
                if sessionid:
                    self.cl.login_by_sessionid(sessionid)
                    self._configure_ssl()
                    account = self.cl.account_info()
                    self.user_id = str(self.cl.user_id)
                    self.username = account.username
                    self.cl.dump_settings(str(SESSION_FILE))
                    return True
            except Exception as e:
                print(f"[!] Raw session login failed: {e}")
                return False

        print("[!] No valid session found. Please run `uv run python login_browser.py` first.")
        return False

    def login_with_credentials(
        self,
        username: str,
        password: str,
        verification_code: str = ""
    ) -> Dict[str, Any]:
        """Log into Instagram with username/password (with legacy fallback) and persist session."""
        uname = username.strip().lower()
        code = verification_code.strip()
        try:
            new_cl = Client()
            self.cl = new_cl
            self._configure_ssl()
            try:
                if code:
                    self.cl.login(uname, password, verification_code=code)
                else:
                    self.cl.login(uname, password)
            except TypeError as te:
                # Fallback to legacy login if Bloks CAA fails with NoneType
                print(f"[!] CAA login TypeError ({te}), trying login_legacy...")
                if hasattr(self.cl, "login_legacy"):
                    self.cl.login_legacy(uname, password, verification_code=code)
                else:
                    raise te

            account = self.cl.account_info()
            self.user_id = str(self.cl.user_id)
            self.username = account.username
            self.cl.dump_settings(str(SESSION_FILE))
            return {
                "status": "success",
                "username": self.username,
                "message": f"Logged in as @{self.username}"
            }
        except Exception as e:
            err_str = str(e)
            low = err_str.lower()
            if "two_factor" in low or "2fa" in low or "verification_code" in low:
                return {
                    "status": "2fa_required",
                    "message": "2FA code required. Enter your 6-digit authenticator/SMS code and tap Login."
                }
            if "challenge" in low or "checkpoint" in low:
                return {
                    "status": "challenge",
                    "message": "Instagram ne cloud IP par security check lagaya hai. Instagram app me 'This was me' approve karein ya Session ID tab se login karein."
                }
            if "nonetype" in low or "int()" in low:
                return {
                    "status": "error",
                    "message": "Instagram cloud IP par password login block kar raha hai. Sabse easy: 'Session ID' tab par tap karke sessionid se 1-click login karein!"
                }
            return {"status": "error", "message": err_str}

    def login_with_sessionid(self, sessionid: str) -> Dict[str, Any]:
        """Log into Instagram using a browser/app sessionid cookie and persist session."""
        try:
            new_cl = Client()
            self.cl = new_cl
            self._configure_ssl()
            self.cl.login_by_sessionid(sessionid.strip())
            account = self.cl.account_info()
            self.user_id = str(self.cl.user_id)
            self.username = account.username
            self.cl.dump_settings(str(SESSION_FILE))
            return {
                "status": "success",
                "username": self.username,
                "message": f"Session connected as @{self.username}"
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def get_account_profile(self) -> Dict[str, Any]:
        """Fetch current user profile details."""
        if not self.user_id:
            raise RuntimeError("Not authenticated")
        info = self.cl.user_info(self.user_id)
        return {
            "pk": info.pk,
            "username": info.username,
            "full_name": info.full_name,
            "follower_count": info.follower_count,
            "following_count": info.following_count,
            "media_count": info.media_count,
            "biography": info.biography,
            "external_url": info.external_url,
            "is_private": info.is_private,
        }

    def get_user_medias(self, amount: int = 10) -> List[Media]:
        """Fetch recent posts of current user."""
        if not self.user_id:
            raise RuntimeError("Not authenticated")
        return self.cl.user_medias(int(self.user_id), amount=amount)

    def post_photo(self, photo_path: str, caption: str) -> Media:
        """Upload a photo post."""
        self._safe_delay(2.0, 4.0)
        resolved_path = Path(photo_path).resolve()
        if not resolved_path.exists():
            raise FileNotFoundError(f"Photo not found at {resolved_path}")
        media = self.cl.photo_upload(str(resolved_path), caption=caption)
        self._safe_delay()
        return media

    def post_album(self, photo_paths: List[str], caption: str) -> Media:
        """Upload a multi-slide carousel/album post."""
        self._safe_delay(2.0, 4.5)
        resolved_paths = []
        for p in photo_paths:
            rp = Path(p).resolve()
            if not rp.exists():
                raise FileNotFoundError(f"Carousel slide not found at {rp}")
            resolved_paths.append(rp)
        media = self.cl.album_upload(resolved_paths, caption=caption)
        self._safe_delay()
        return media

    def post_reel(self, video_path: str, caption: str, thumbnail_path: Optional[str] = None) -> Media:
        """Upload a reel/video post."""
        self._safe_delay(2.0, 5.0)
        resolved_path = Path(video_path).resolve()
        if not resolved_path.exists():
            raise FileNotFoundError(f"Video not found at {resolved_path}")
        media = self.cl.clip_upload(str(resolved_path), caption=caption, thumbnail=thumbnail_path)
        self._safe_delay()
        return media

    def get_direct_threads(self, amount: int = 15) -> List[Any]:
        """Fetch recent direct message inbox threads."""
        self._safe_delay(1.0, 2.5)
        return self.cl.direct_threads(amount=amount)

    def send_direct_message(self, text: str, user_ids: Optional[List[int]] = None, thread_id: Optional[str] = None) -> Any:
        """Send a direct message to a user or thread."""
        self._safe_delay(1.5, 3.5)
        if thread_id:
            return self.cl.direct_send(text, thread_ids=[thread_id])
        elif user_ids:
            return self.cl.direct_send(text, user_ids=user_ids)
        else:
            raise ValueError("Either user_ids or thread_id must be provided")

    def get_media_comments(self, media_id: str, amount: int = 20) -> List[Any]:
        """Fetch comments on a specific post."""
        self._safe_delay(1.0, 2.0)
        return self.cl.media_comments(media_id, amount=amount)

    def reply_to_comment(self, media_id: str, text: str, replied_to_comment_id: Optional[str] = None) -> Any:
        """Post a comment reply."""
        self._safe_delay(2.0, 4.0)
        return self.cl.media_comment(media_id, text, replied_to_comment_id=replied_to_comment_id)
