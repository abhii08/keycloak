from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from keycloak import KeycloakOpenID
from jose import jwt, JWTError
from config import get_settings

settings = get_settings()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

keycloak_openid = KeycloakOpenID(
    server_url=settings.keycloak_server_url,
    client_id=settings.keycloak_client_id,
    realm_name=settings.keycloak_realm,
    client_secret_key=settings.keycloak_client_secret
)

async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Verify token with Keycloak
        token_info = keycloak_openid.introspect(token)
        
        if not token_info.get("active"):
            raise credentials_exception
        
        # Decode token to get user info
        decoded_token = keycloak_openid.decode_token(
            token,
            validate=True
        )
        
        user_id = decoded_token.get("sub")
        if user_id is None:
            raise credentials_exception
            
        return {
            "user_id": user_id,
            "username": decoded_token.get("preferred_username"),
            "email": decoded_token.get("email"),
            "roles": decoded_token.get("realm_access", {}).get("roles", [])
        }
    except Exception as e:
        raise credentials_exception

def require_role(required_role: str):
    async def role_checker(current_user: dict = Depends(get_current_user)):
        if required_role not in current_user.get("roles", []):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Role '{required_role}' is required"
            )
        return current_user
    return role_checker