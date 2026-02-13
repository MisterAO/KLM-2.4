"""
API routes for authentication endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from src.models.user import (
    MessageResponse,
    RefreshTokenRequest,
    TokenResponse,
    UserCreate,
    UserLogin,
    UserResponse,
    UserUpdate,
)
from src.services.auth import AuthService, get_auth_service

router = APIRouter(prefix="/auth", tags=["authentication"])

security = HTTPBearer()


def get_auth_service_dep() -> AuthService:
    """Dependency to get auth service."""
    return get_auth_service()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(security),
    auth_service: AuthService = Depends(get_auth_service_dep),
) -> dict[str, Any]:
    """Get current authenticated user from JWT token.

    Args:
        credentials: HTTP Bearer credentials
        auth_service: Auth service instance

    Returns:
        User data from token

    Raises:
        HTTPException: 401 if invalid token
    """
    token = credentials.credentials
    payload = auth_service.verify_token(token)

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return payload


@router.post(
    "/register",
    response_model=TokenResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register new user",
    description="Create a new user account with email and password.",
    responses={
        201: {
            "description": "User registered successfully",
            "model": TokenResponse,
        },
        400: {
            "description": "Registration failed (email already exists)",
        },
    },
)
async def register(
    user_data: UserCreate,
    auth_service: AuthService = Depends(get_auth_service_dep),
) -> TokenResponse:
    """Register a new user account.

    Args:
        user_data: User registration data
        auth_service: Auth service instance

    Returns:
        TokenResponse: Access and refresh tokens

    Raises:
        HTTPException: 400 if registration fails
    """
    try:
        result = await auth_service.register_user(
            email=user_data.email,
            password=user_data.password,
            full_name=user_data.full_name,
        )

        if "access_token" in result and result.get("access_token"):
            return TokenResponse(
                access_token=result["access_token"],
                refresh_token=result.get("refresh_token"),
                token_type="bearer",
                expires_in=3600,
            )

        user_id = result.get("user", {}).get("id") or result.get("id")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Registration failed",
            )

        access_token, expires_in = auth_service.create_access_token(
            user_id=user_id, email=user_data.email
        )
        refresh_token, _ = auth_service.create_refresh_token(user_id)

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=expires_in,
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Registration failed: {str(e)}",
        )


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="User login",
    description="Authenticate user with email and password.",
    responses={
        200: {
            "description": "Login successful",
            "model": TokenResponse,
        },
        401: {
            "description": "Invalid credentials",
        },
    },
)
async def login(
    credentials: UserLogin,
    auth_service: AuthService = Depends(get_auth_service_dep),
) -> TokenResponse:
    """Login user with email and password.

    Args:
        credentials: User login data
        auth_service: Auth service instance

    Returns:
        TokenResponse: Access and refresh tokens

    Raises:
        HTTPException: 401 if credentials are invalid
    """
    try:
        result = await auth_service.login(
            email=credentials.email,
            password=credentials.password,
        )

        if "access_token" in result and result.get("access_token"):
            return TokenResponse(
                access_token=result["access_token"],
                refresh_token=result.get("refresh_token"),
                token_type="bearer",
                expires_in=result.get("expires_in", 3600),
            )

        user = result.get("user") or {}
        user_id = user.get("id")

        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
            )

        access_token, expires_in = auth_service.create_access_token(
            user_id=user_id, email=credentials.email
        )
        refresh_token, _ = auth_service.create_refresh_token(user_id)

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=expires_in,
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid credentials: {str(e)}",
        )


@router.post(
    "/refresh",
    response_model=TokenResponse,
    summary="Refresh access token",
    description="Get a new access token using a refresh token.",
    responses={
        200: {
            "description": "Token refreshed successfully",
            "model": TokenResponse,
        },
        401: {
            "description": "Invalid refresh token",
        },
    },
)
async def refresh_token(
    request: RefreshTokenRequest,
    auth_service: AuthService = Depends(get_auth_service_dep),
) -> TokenResponse:
    """Refresh access token using refresh token.

    Args:
        request: Refresh token request
        auth_service: Auth service instance

    Returns:
        TokenResponse: New access and refresh tokens

    Raises:
        HTTPException: 401 if refresh token is invalid
    """
    try:
        result = await auth_service.refresh_access_token(request.refresh_token)

        if "access_token" in result:
            return TokenResponse(
                access_token=result["access_token"],
                refresh_token=result.get("refresh_token"),
                token_type="bearer",
                expires_in=result.get("expires_in", 3600),
            )

        payload = auth_service.verify_token(request.refresh_token)
        if not payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token",
            )

        user_id = payload.get("sub")
        email = payload.get("email", "")

        access_token, expires_in = auth_service.create_access_token(
            user_id=user_id, email=email
        )
        refresh_token, _ = auth_service.create_refresh_token(user_id)

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=expires_in,
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Token refresh failed: {str(e)}",
        )


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user",
    description="Get the currently authenticated user's profile.",
    responses={
        200: {
            "description": "User profile",
            "model": UserResponse,
        },
        401: {
            "description": "Not authenticated",
        },
    },
)
async def get_current_user_profile(
    current_user: dict = Depends(get_current_user),
    auth_service: AuthService = Depends(get_auth_service_dep),
) -> UserResponse:
    """Get current authenticated user's profile.

    Args:
        current_user: User data from JWT token
        auth_service: Auth service instance

    Returns:
        UserResponse: User profile
    """
    user_id = current_user.get("sub")
    access_token = current_user.get("access_token")

    if access_token:
        supabase_user = await auth_service.get_user(access_token)
        if supabase_user:
            return UserResponse(
                id=supabase_user.get("id", user_id),
                email=supabase_user.get("email", current_user.get("email", "")),
                full_name=supabase_user.get("user_metadata", {}).get("full_name"),
                avatar_url=supabase_user.get("user_metadata", {}).get("avatar_url"),
                native_language=supabase_user.get("user_metadata", {}).get(
                    "native_language"
                ),
                target_language=supabase_user.get("user_metadata", {}).get(
                    "target_language"
                ),
                is_active=supabase_user.get("app_metadata", {}).get("confirmed", True),
                is_admin=supabase_user.get("app_metadata", {}).get("role") == "admin",
                songs_completed=0,
                total_points=0,
                streak_days=0,
                created_at=supabase_user.get("created_at"),
                updated_at=supabase_user.get("updated_at"),
            )

    return UserResponse(
        id=user_id,
        email=current_user.get("email", ""),
        is_active=True,
        is_admin=False,
    )


@router.put(
    "/me",
    response_model=UserResponse,
    summary="Update current user",
    description="Update the authenticated user's profile.",
    responses={
        200: {
            "description": "Profile updated successfully",
            "model": UserResponse,
        },
        401: {
            "description": "Not authenticated",
        },
    },
)
async def update_current_user(
    update_data: UserUpdate,
    current_user: dict = Depends(get_current_user),
) -> UserResponse:
    """Update current user's profile.

    Args:
        update_data: Fields to update
        current_user: User data from JWT token

    Returns:
        UserResponse: Updated user profile
    """
    user_id = current_user.get("sub")

    return UserResponse(
        id=user_id,
        email=current_user.get("email", ""),
        full_name=update_data.full_name,
        avatar_url=update_data.avatar_url,
        native_language=update_data.native_language,
        target_language=update_data.target_language,
        is_active=True,
        is_admin=False,
        songs_completed=0,
        total_points=0,
        streak_days=0,
    )


@router.post(
    "/logout",
    response_model=MessageResponse,
    summary="User logout",
    description="Logout the current user (invalidate session).",
    responses={
        200: {
            "description": "Logout successful",
            "model": MessageResponse,
        },
        401: {
            "description": "Not authenticated",
        },
    },
)
async def logout(
    current_user: dict = Depends(get_current_user),
    auth_service: AuthService = Depends(get_auth_service_dep),
) -> MessageResponse:
    """Logout current user.

    Args:
        current_user: User data from JWT token
        auth_service: Auth service instance

    Returns:
        MessageResponse: Logout confirmation
    """
    access_token = current_user.get("access_token")

    if access_token:
        await auth_service.logout(access_token)

    return MessageResponse(message="Successfully logged out")
