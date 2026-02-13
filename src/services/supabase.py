"""
Supabase HTTP client - bypasses Python package requirement.
Uses httpx to call Supabase REST API directly.
"""

import os
from functools import lru_cache
from typing import Any

import httpx


class SupabaseHTTPClient:
    """HTTP client for Supabase REST API."""

    def __init__(self, base_url: str, api_key: str):
        """Initialize HTTP client.

        Args:
            base_url: Supabase project URL
            api_key: Supabase anon/service key
        """
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

        # Create client with headers
        self.client = httpx.AsyncClient(
            headers={
                "apikey": api_key,
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            timeout=30.0,
        )

    def table(self, table_name: str) -> "TableQuery":
        """Get query builder for a table.

        Args:
            table_name: Name of the table

        Returns:
            TableQuery: Query builder
        """
        return TableQuery(self, table_name)


class TableQuery:
    """Query builder for Supabase tables."""

    def __init__(self, client: SupabaseHTTPClient, table_name: str):
        self.client = client
        self.table_name = table_name
        self.params = {}
        self.headers = {}

    def select(self, columns: str = "*", count: str | None = None):
        """Select columns."""
        self.params["select"] = columns
        if count:
            self.headers["Prefer"] = f"count={count}"
        return self

    def insert(self, data: dict):
        """Insert data."""
        self.method = "POST"
        self.data = data
        return self

    def update(self, data: dict):
        """Update data."""
        self.method = "PATCH"
        self.data = data
        return self

    def delete(self):
        """Delete rows."""
        self.method = "DELETE"
        return self

    def eq(self, column: str, value: Any):
        """Equals filter."""
        self.params[column] = f"eq.{value}"
        return self

    def ilike(self, column: str, pattern: str):
        """Case-insensitive like filter."""
        self.params[column] = f"ilike.{pattern}"
        return self

    def range(self, start: int, end: int):
        """Pagination range."""
        self.headers["Range"] = f"{start}-{end}"
        return self

    def single(self):
        """Return single row."""
        self.headers["Accept"] = "application/vnd.pgrst.object+json"
        return self

    async def execute(self):
        """Execute the query."""
        url = f"{self.client.base_url}/rest/v1/{self.table_name}"

        # Determine method
        method = getattr(self, "method", "GET")

        try:
            if method == "GET":
                response = await self.client.client.get(
                    url, params=self.params, headers=self.headers
                )
            elif method == "POST":
                response = await self.client.client.post(
                    url, json=self.data, params=self.params, headers=self.headers
                )
            elif method == "PATCH":
                response = await self.client.client.patch(
                    url, json=self.data, params=self.params, headers=self.headers
                )
            elif method == "DELETE":
                response = await self.client.client.delete(
                    url, params=self.params, headers=self.headers
                )
            else:
                raise ValueError(f"Unknown method: {method}")

            # Handle response
            if response.status_code >= 400:
                raise Exception(
                    f"Supabase error: {response.status_code} - {response.text}"
                )

            # Parse response
            data = response.json() if response.text else []

            # Get count from header if present
            content_range = response.headers.get("Content-Range", "")
            count = None
            if content_range and "/" in content_range:
                count = int(content_range.split("/")[-1])

            # Return mock response object
            return MockResponse(data=data, count=count)

        except Exception as e:
            print(f"Supabase query error: {e}")
            raise


class MockResponse:
    """Mock response object for compatibility."""

    def __init__(self, data: Any, count: int | None = None):
        self.data = data if isinstance(data, list) else [data] if data else []
        self.count = count


@lru_cache
def get_supabase_client() -> SupabaseHTTPClient:
    """Get Supabase HTTP client.

    Returns:
        SupabaseHTTPClient: HTTP client for Supabase
    """
    supabase_url = os.getenv("SUPABASE_URL", "http://localhost:54321")
    supabase_key = os.getenv(
        "SUPABASE_ANON_KEY",
        "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inhtc2l3Y2Jzc2Nwc2lkbXFlZmVyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3MDQwMDAwMDAsImV4cCI6MjAxOTU3NjAwMH0.example",
    )

    return SupabaseHTTPClient(supabase_url, supabase_key)


def get_supabase_admin_client() -> SupabaseHTTPClient:
    """Get Supabase admin client."""
    return get_supabase_client()
