"""
Authentication API Endpoints
Endpoints untuk login, register, dan user management
"""

from fastapi import APIRouter, HTTPException, Depends, status
from app.models.user import UserLogin, UserCreate, UserResponse, Token
from app.services.user_service import user_service
from app.services.auth_service import auth_service, get_current_user, require_admin
from datetime import timedelta

router = APIRouter()


@router.post("/login", response_model=Token)
async def login(user_login: UserLogin):
    """Login endpoint"""
    # Authenticate user
    user = user_service.authenticate_user(user_login.username, user_login.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=60 * 24)  # 24 hours
    access_token = auth_service.create_access_token(
        data={
            "sub": user["username"],
            "user_id": user["user_id"],
            "role": user["role"]
        },
        expires_delta=access_token_expires
    )
    
    # Prepare user response (exclude password)
    user_response = UserResponse(
        user_id=user["user_id"],
        username=user["username"],
        email=user["email"],
        full_name=user.get("full_name"),
        role=user["role"],
        is_active=user["is_active"],
        created_at=user["created_at"],
        last_login=user.get("last_login")
    )
    
    return Token(
        access_token=access_token,
        user=user_response
    )


@router.post("/register", response_model=UserResponse)
async def register(user_create: UserCreate):
    """Register new user (public endpoint)"""
    try:
        # Create user
        user_id = user_service.create_user(
            username=user_create.username,
            email=user_create.email,
            password=user_create.password,
            full_name=user_create.full_name,
            role='user'  # Default role
        )
        
        # Get created user
        user = user_service.get_user_by_username(user_create.username)
        
        return UserResponse(
            user_id=user["user_id"],
            username=user["username"],
            email=user["email"],
            full_name=user.get("full_name"),
            role=user["role"],
            is_active=user["is_active"],
            created_at=user["created_at"],
            last_login=None
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    """Get current user information"""
    user = user_service.get_user_by_username(current_user["username"])
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(
        user_id=user["user_id"],
        username=user["username"],
        email=user["email"],
        full_name=user.get("full_name"),
        role=user["role"],
        is_active=user["is_active"],
        created_at=user["created_at"],
        last_login=user.get("last_login")
    )


@router.get("/users", response_model=list[UserResponse])
async def get_all_users(current_user: dict = Depends(require_admin)):
    """Get all users (admin only)"""
    users = user_service.get_all_users()
    
    return [
        UserResponse(
            user_id=u["user_id"],
            username=u["username"],
            email=u["email"],
            full_name=u.get("full_name"),
            role=u["role"],
            is_active=u["is_active"],
            created_at=u["created_at"],
            last_login=u.get("last_login")
        )
        for u in users
    ]


@router.post("/logout")
async def logout(current_user: dict = Depends(get_current_user)):
    """Logout endpoint (client should discard token)"""
    return {
        "message": "Successfully logged out",
        "username": current_user["username"]
    }
