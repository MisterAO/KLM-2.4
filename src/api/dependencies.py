# API Dependencies
# Authentication and authorization utilities
#

from src.services.supabase import get_supabase


async def get_current_user() -> dict:
    """Get current authenticated user from Supabase token.

    In production, this validates the JWT token and returns user info.
    For now, returns a demo user for development.
    """
    supabase = get_supabase()
    # In production, extract user from Authorization header
    # For demo: return first user from database
    result = supabase.table("users").select("*").limit(1).execute()

    if result.data:
        return result.data[0]

    return {
        "id": "00000000-0000-0000-0000-000000000001",
        "email": "demo@example.com",
        "name": "Demo User",
    }
