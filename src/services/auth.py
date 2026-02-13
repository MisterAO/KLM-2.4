"""
Authentication Service

Handles user authentication with Supabase Auth.
"""

import os
from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import uuid4

import httpx
from jose import JWTError, jwt


class AuthService:
    """Authentication service using Supabase Auth."""

    def __init__(self):
        """Initialize auth service."""
        self.supabase_url = os.getenv("SUPABASE_URL", "http://localhost:54321")
        self.supabase_key = os.getenv(
            "SUPABASE_ANON_KEY",
            "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inhtc2l3Y2Jzc2Nwc2lkbXFlZmVyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3MDQwMDAwMDAsImV4cCI6MjAxOTU3NjAwMH0.example",
        )
        self.jwt_secret = os.getenv(
            "JWT_SECRET", "your-super-secret-key-change-in-production"
        )
        self.jwt_algorithm = "HS256"
        self.access_token_expire_minutes = int(
            os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60")
        )
        self.refresh_token_expire_days = int(
            os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7")
        )

    async def _call_supabase_auth(self, endpoint: str, data: dict) -> dict[str, Any]:
        """Call Supabase Auth endpoint.

        Args:
            endpoint: Auth endpoint (signup, token, user)
            data: Request body data

        Returns:
            Response data from Supabase
        """
        url = f"{self.supabase_url}/auth/v1{endpoint}"
        headers = {
            "apikey": self.supabase_key,
            "Content-Type": "application/json",
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=data, headers=headers)
            response.raise_for_status()
            return response.json()

    def create_access_token(self, user_id: str, email: str) -> tuple[str, int]:
        """Create JWT access token.

        Args:
            user_id: User UUID
            email: User email

        Returns:
            Tuple of (token, expires_in_seconds)
        """
        expires_delta = timedelta(minutes=self.access_token_expire_minutes)
        expire = datetime.now(UTC) + expires_delta

        payload = {
            "sub": user_id,
            "email": email,
            "type": "access",
            "exp": expire,
            "iat": datetime.now(UTC),
            "jti": str(uuid4()),
        }

        token = jwt.encode(payload, self.jwt_secret, algorithm=self.jwt_algorithm)
        return token, int(expires_delta.total_seconds())

    def create_refresh_token(self, user_id: str) -> tuple[str, int]:
        """Create JWT refresh token.

        Args:
            user_id: User UUID

        Returns:
            Tuple of (token, expires_in_seconds)
        """
        expires_delta = timedelta(days=self.refresh_token_expire_days)
        expire = datetime.now(UTC) + expires_delta

        payload = {
            "sub": user_id,
            "type": "refresh",
            "exp": expire,
            "iat": datetime.now(UTC),
            "jti": str(uuid4()),
        }

        token = jwt.encode(payload, self.jwt_secret, algorithm=self.jwt_algorithm)
        return token, int(expires_delta.total_seconds())

    def verify_token(self, token: str) -> dict[str, Any] | None:
        """Verify and decode JWT token.

        Args:
            token: JWT token

        Returns:
            Decoded token payload or None if invalid
        """
        try:
            payload = jwt.decode(
                token, self.jwt_secret, algorithms=[self.jwt_algorithm]
            )
            return payload
        except JWTError:
            return None

    async def register_user(
        self, email: str, password: str, full_name: str | None = None
    ) -> dict[str, Any]:
        """Register a new user with Supabase Auth.

        Args:
            email: User email
            password: User password
            full_name: Optional full name

        Returns:
            User data including ID
        """
        data = {
            "email": email,
            "password": password,
            "data": {"full_name": full_name} if full_name else {},
        }
        return await self._call_supabase_auth("/signup", data)

    async def login(self, email: str, password: str) -> dict[str, Any]:
        """Login user with email and password.

        Args:
            email: User email
            password: User password

        Returns:
            Session data including tokens
        """
        data = {"email": email, "password": password}
        return await self._call_supabase_auth("/token?grant_type=password", data)

    async def refresh_access_token(self, refresh_token: str) -> dict[str, Any]:
        """Refresh access token.

        Args:
            refresh_token: JWT refresh token

        Returns:
            New session data
        """
        data = {"refresh_token": refresh_token}
        return await self._call_supabase_auth("/token?grant_type=refresh_token", data)

    async def get_user(self, access_token: str) -> dict[str, Any] | None:
        """Get current user info.

        Args:
            access_token: User access token

        Returns:
            User data or None
        """
        url = f"{self.supabase_url}/auth/v1/user"
        headers = {
            "apikey": self.supabase_key,
            "Authorization": f"Bearer {access_token}",
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, headers=headers)
                if response.status_code == 200:
                    return response.json()
            except Exception:
                pass
        return None

    async def logout(self, access_token: str) -> bool:
        """Logout user (invalidate session).

        Args:
            access_token: User access token

        Returns:
            True if successful
        """
        url = f"{self.supabase_url}/auth/v1/logout"
        headers = {
            "apikey": self.supabase_key,
            "Authorization": f"Bearer {access_token}",
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(url, headers=headers)
                return response.status_code in (200, 204)
            except Exception:
                return False


_auth_service: AuthService | None = None


def get_auth_service() -> AuthService:
    """Get auth service instance."""
    global _auth_service
    if _auth_service is None:
        _auth_service = AuthService()
    return _auth_service
