"""
Auto-generated middleware file
Contains middleware functions and groups defined in the collection
"""

import os
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable, List, Dict, Any
import jwt
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from textwrap import dedent


# Middleware: CORS Middleware
# Slug: cors_middleware
async def cors_middleware(request: Request) -> Dict[str, Any]:
    """
    CORS Middleware
    Generated from middleware ID: mid_caa9e1c2800c4f60b05450e3b2932428
    """
    try:

        def setup_cors_middleware(app: FastAPI):
            """
            Setup CORS middleware with configuration from environment variables
            """

            # Get CORS configuration from environment variables
            origins = os.getenv("CORS_ORIGIN", "*").split(",")
            methods = os.getenv("CORS_METHOD", "GET,POST,PUT,DELETE,OPTIONS").split(",")
            allowed_headers = os.getenv("CORS_HEADERS", "*").split(",")
            exposed_headers = (
                os.getenv("CORS_EXPOSED_HEADERS", "").split(",")
                if os.getenv("CORS_EXPOSED_HEADERS")
                else []
            )
            credentials = os.getenv("CORS_CREDENTIALS", "false").lower() == "true"
            max_age = int(os.getenv("CORS_MAX_AGE", "3600"))

            # Add CORS middleware
            app.add_middleware(
                CORSMiddleware,
                allow_origins=origins,
                allow_credentials=credentials,
                allow_methods=methods,
                allow_headers=allowed_headers,
                expose_headers=exposed_headers,
                max_age=max_age,
            )

            return app

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: Auth Package Middleware
# Slug: auth_package_middleware
async def auth_package_middleware(request: Request) -> Dict[str, Any]:
    """
    Auth Package Middleware
    Generated from middleware ID: mid_77de96b784754c178c0eba8e3f7176e5
    """
    try:
        # Authorization:Bearer  = request.headers.get('Authorization')

        import logging
        import os
        import jwt
        from fastapi import HTTPException
        from sqlalchemy import text
        from database import SessionLocal

        # Configure logging
        logger = logging.getLogger(__name__)

        # Define public paths that don't require authentication
        public_paths = [
            "/mayson/auth/2fa/email/login",
            "/mayson/auth/2fa/email/register",
            "/mayson/auth/2fa/email/verify",
            "/mayson/auth/otp/email/login",
            "/mayson/auth/otp/email/verify",
            "/mayson/auth/magic/email/login",
            "/mayson/auth/magic/mobile/login",
            "/mayson/auth/magic/verify",
            "/mayson/auth/user/login",
            "/mayson/auth/user/register",
            "/mayson/sso/auth/callback/",
            "/mayson/sso/auth/login/github",
            "/mayson/sso/auth/login/google",
            "/docs",
            "/openapi.json",
            "/redoc",
            "/metrics",
            "/health",
            "/healthz",
            "/favicon.ico",
        ]

        # Get the request path
        request_path = request.url.path

        # Check if any public path is in the request path
        if any(public_path in request_path for public_path in public_paths):
            logger.debug(f"Skipping authentication for public path: {request_path}")
            return {}

        # Get configuration from environment variables
        auth_package_secret_key = """BVTF-ynji_OsF2kQJd8LuUFOfsA22r_bvxmGo6liuBo="""
        auth_package_encryption = os.getenv("AUTH_P_ENCRYPTION", "HS256")
        auth_package_existing_db = (
            os.getenv("AUTH_P_EXISTING_DB", "true").lower() == "true"
        )
        auth_package_table_name = os.getenv("AUTH_P_TABLE_NAME", "mayson_platform_auth")
        auth_package_identity_key = os.getenv("AUTH_P_IDENTITY_KEY", "email")

        # Extract JWT token from Authorization header
        auth_header = request.headers.get("Authorization") or request.headers.get(
            "authorization"
        )

        if not auth_header:
            logger.warning(f"No Authorization header found for {request.url.path}")
            raise HTTPException(status_code=401, detail="Authorization header missing")

        # Extract token from "Bearer <token>" format
        token = None
        if auth_header.startswith("Bearer ") or auth_header.startswith("bearer "):
            token = auth_header[7:]
        else:
            token = auth_header

        try:
            # Decode and verify JWT token
            decoded_token = jwt.decode(
                token, auth_package_secret_key, algorithms=[auth_package_encryption]
            )

            logger.debug(
                f"JWT decoded successfully. Token contains: {list(decoded_token.keys())}"
            )

            # Extract user data from the 'data' field (as per your login service structure)
            if "data" not in decoded_token:
                raise HTTPException(
                    status_code=401,
                    detail="Invalid token structure: 'data' field not found",
                )

            user_data = decoded_token["data"]

            # Validate against database if enabled
            if auth_package_existing_db:
                if auth_package_identity_key not in user_data:
                    raise HTTPException(
                        status_code=401,
                        detail=f"Invalid token: required field '{auth_package_identity_key}' not found in token data",
                    )

                token_value = user_data[auth_package_identity_key]

                # Validate user exists in database
                db = SessionLocal()
                try:
                    query = text(
                        f"SELECT COUNT(*) FROM {auth_package_table_name} WHERE {auth_package_identity_key} = :value"
                    )
                    result = db.execute(query, {"value": token_value})
                    count = result.scalar()

                    if count == 0:
                        logger.warning(f"User {token_value} not found in database")
                        raise HTTPException(
                            status_code=401,
                            detail="Invalid token: user not found or inactive",
                        )

                    logger.debug(f"User {token_value} validated successfully")
                except Exception as e:
                    logger.error(f"Database validation error: {str(e)}")
                    raise HTTPException(
                        status_code=500,
                        detail=f"Error validating token against database: {str(e)}",
                    )
                finally:
                    db.close()

            # Store decoded token in request state for use in route handlers
            request.state.auth_package_middleware = {
                "table_data": {
                    "table_name": auth_package_table_name,
                    "identity_key": auth_package_identity_key,
                }
            }
            request.state.decoded_token = decoded_token
            request.state.token_user_data = user_data
            request.state.token_user = user_data.get(auth_package_identity_key)

            logger.debug(
                f"Token validated successfully for user: {user_data.get(auth_package_identity_key)}"
            )

            return {"user_data": user_data, "decoded_token": decoded_token}

        except jwt.ExpiredSignatureError:
            logger.warning(f"JWT token has expired for {request.url.path}")
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError as e:
            logger.warning(f"Invalid JWT token for {request.url.path}: {str(e)}")
            raise HTTPException(status_code=401, detail="Invalid token")
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Token validation error: {str(e)}", exc_info=True)
            raise HTTPException(
                status_code=500,
                detail=f"Internal server error during authentication: {str(e)}",
            )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: Razorpay Integration Middleware
# Slug: razorpay_integration_middleware
async def razorpay_integration_middleware(request: Request) -> Dict[str, Any]:
    """
    Razorpay Integration Middleware
    Generated from middleware ID: mid_29efeb4bcb264b3ba2f59c3613c9f18a
    """
    try:
        import logging
        import os
        import json
        import httpx
        from datetime import datetime, timezone, timedelta
        from fastapi import HTTPException
        from sqlalchemy import text
        from database import SessionLocal

        logger = logging.getLogger(__name__)

        PROVIDER = "razorpay"
        INTEGRATION_TABLE = "mayson_integrations"
        EXPIRY_SAFETY_WINDOW_SECONDS = 60
        # Match with `in` so /api/... or /{rpn}/api/... still hit these routes.
        PROTECTED_PREFIXES = ["/razorpay_integration"]
        PUBLIC_PATHS = ["/razorpay_integration/webhook"]

        request_path = request.url.path

        if any(path in request_path for path in PUBLIC_PATHS):
            logger.debug(f"Public Razorpay webhook path: {request_path}")
            return {}

        if not any(prefix in request_path for prefix in PROTECTED_PREFIXES):
            logger.debug(f"Skipping Razorpay middleware for path: {request_path}")
            return {}

        # Partner OAuth credentials — required for token refresh (deployed app env)
        RAZORPAY_TEST_CLIENT_ID = (
            os.getenv("RAZORPAY_OAUTH_CLIENT_ID_TEST")
            or os.getenv("razorpay_oauth_client_id_test")
            or os.getenv("RAZORPAY_PARTNER_TEST_CLIENT_ID")
            or os.getenv("razorpay_partner_test_client_id")
        )
        RAZORPAY_TEST_CLIENT_SECRET = (
            os.getenv("RAZORPAY_OAUTH_CLIENT_SECRET_TEST")
            or os.getenv("razorpay_oauth_client_secret_test")
            or os.getenv("RAZORPAY_PARTNER_TEST_CLIENT_SECRET")
            or os.getenv("razorpay_partner_test_client_secret")
        )
        RAZORPAY_LIVE_CLIENT_ID = (
            os.getenv("RAZORPAY_OAUTH_CLIENT_ID_LIVE")
            or os.getenv("RAZORPAY_OAUTH_CLIENT_ID")
            or os.getenv("razorpay_oauth_client_id_live")
            or os.getenv("razorpay_oauth_client_id")
            or os.getenv("RAZORPAY_PARTNER_LIVE_CLIENT_ID")
            or os.getenv("razorpay_partner_live_client_id")
        )
        RAZORPAY_LIVE_CLIENT_SECRET = (
            os.getenv("RAZORPAY_OAUTH_CLIENT_SECRET_LIVE")
            or os.getenv("RAZORPAY_OAUTH_CLIENT_SECRET")
            or os.getenv("razorpay_oauth_client_secret_live")
            or os.getenv("razorpay_oauth_client_secret")
            or os.getenv("RAZORPAY_PARTNER_LIVE_CLIENT_SECRET")
            or os.getenv("razorpay_partner_live_client_secret")
        )
        RAZORPAY_TOKEN_URL = "https://auth.razorpay.com/token"

        db = SessionLocal()
        try:
            query = text(
                f"SELECT id, access_token, refresh_token, expires_in, expires_at, token_metadata "
                f"FROM {INTEGRATION_TABLE} "
                f"WHERE provider = :provider AND is_active = true "
                f"ORDER BY updated_at DESC LIMIT 1"
            )
            row = db.execute(query, {"provider": PROVIDER}).fetchone()

            if not row:
                raise HTTPException(
                    status_code=401,
                    detail="No active Razorpay integration found. Please connect via Studio.",
                )

            (
                conn_id,
                access_token,
                refresh_token,
                expires_in,
                expires_at,
                token_metadata_raw,
            ) = row

            # Parse metadata
            token_metadata = {}
            if token_metadata_raw:
                try:
                    token_metadata = (
                        json.loads(token_metadata_raw)
                        if isinstance(token_metadata_raw, str)
                        else token_metadata_raw
                    )
                except Exception:
                    pass

            environment = token_metadata.get("environment", "test")
            public_token = token_metadata.get("public_token")
            razorpay_account_id = token_metadata.get("razorpay_account_id")
            webhook_secret = token_metadata.get("webhook_secret")

            # Check expiry and refresh if needed
            now = datetime.now(timezone.utc)
            now_naive = now.replace(tzinfo=None)
            now_naive_str = now_naive.isoformat()

            if expires_at:
                expires_at_dt = (
                    datetime.fromisoformat(expires_at)
                    if isinstance(expires_at, str)
                    else expires_at
                )
                if expires_at_dt.tzinfo is None:
                    expires_at_dt = expires_at_dt.replace(tzinfo=timezone.utc)

                needs_refresh = (
                    now + timedelta(seconds=EXPIRY_SAFETY_WINDOW_SECONDS)
                ) >= expires_at_dt

                if needs_refresh and refresh_token:
                    client_id = (
                        RAZORPAY_LIVE_CLIENT_ID
                        if environment == "live"
                        else RAZORPAY_TEST_CLIENT_ID
                    )
                    client_secret = (
                        RAZORPAY_LIVE_CLIENT_SECRET
                        if environment == "live"
                        else RAZORPAY_TEST_CLIENT_SECRET
                    )

                    if client_id and client_secret:
                        logger.info(
                            f"Refreshing Razorpay access token (id={conn_id}, env={environment})"
                        )
                        try:
                            refresh_response = httpx.post(
                                RAZORPAY_TOKEN_URL,
                                data={
                                    "grant_type": "refresh_token",
                                    "refresh_token": refresh_token,
                                    "client_id": client_id,
                                    "client_secret": client_secret,
                                },
                                headers={
                                    "Accept": "application/json",
                                    "Content-Type": "application/x-www-form-urlencoded",
                                },
                                timeout=15.0,
                            )
                            refresh_response.raise_for_status()
                            new_tokens = refresh_response.json()
                            new_access_token = new_tokens["access_token"]
                            new_refresh_token = new_tokens.get(
                                "refresh_token", refresh_token
                            )
                            new_expires_in = new_tokens.get(
                                "expires_in", expires_in or 3600
                            )
                            new_expires_at = now + timedelta(seconds=new_expires_in)
                            new_public_token = new_tokens.get(
                                "public_token", public_token
                            )

                            updated_metadata = dict(token_metadata)
                            if new_public_token:
                                updated_metadata["public_token"] = new_public_token
                                public_token = new_public_token

                            db.execute(
                                text(
                                    f"UPDATE {INTEGRATION_TABLE} SET is_active = false, updated_at = :now WHERE id = :id"
                                ),
                                {"id": conn_id, "now": now_naive_str},
                            )
                            db.execute(
                                text(
                                    f"INSERT INTO {INTEGRATION_TABLE} "
                                    f"(provider, access_token, token_type, refresh_token, "
                                    f" expires_in, expires_at, scope, token_metadata, is_active, connected_at, updated_at) "
                                    f"VALUES (:provider, :access_token, :token_type, :refresh_token, "
                                    f"        :expires_in, :expires_at, :scope, :token_metadata, true, :now, :now)"
                                ),
                                {
                                    "provider": PROVIDER,
                                    "access_token": new_access_token,
                                    "token_type": "Bearer",
                                    "refresh_token": new_refresh_token,
                                    "expires_in": new_expires_in,
                                    "expires_at": new_expires_at.replace(
                                        tzinfo=None
                                    ).isoformat(),
                                    "scope": None,
                                    "token_metadata": json.dumps(updated_metadata),
                                    "now": now_naive_str,
                                },
                            )
                            db.commit()
                            access_token = new_access_token
                        except Exception as exc:
                            logger.error(f"Razorpay token refresh failed: {exc}")

        except Exception as e:
            logger.exception(str(e))
            raise

        finally:
            db.close()

        # Expose integration state for downstream code blocks
        integration_ns = getattr(request.state, "integration", None)
        if integration_ns is None:
            integration_ns = type("IntegrationState", (), {})()
            request.state.integration = integration_ns

        provider_ns = getattr(integration_ns, PROVIDER, None)
        if provider_ns is None:
            provider_ns = type("RazorpayIntegrationState", (), {})()
            setattr(integration_ns, PROVIDER, provider_ns)

        provider_ns.token = access_token
        provider_ns.public_token = public_token
        provider_ns.environment = environment
        provider_ns.razorpay_account_id = razorpay_account_id
        provider_ns.webhook_secret = webhook_secret

        # Legacy flat aliases
        request.state.integration_token = access_token
        request.state.integration_provider = PROVIDER

        return {
            "integration_token": access_token,
            "public_token": public_token,
            "environment": environment,
            "razorpay_account_id": razorpay_account_id,
            "webhook_secret": webhook_secret,
            "integration_provider": PROVIDER,
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware Group Dependency Functions


async def platform_auth_platform_auth_middleware_group_dependency(
    request: Request,
) -> Dict[str, Any]:
    """
    Dependency function for middleware group: platform_auth_platform_auth_middleware_group
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute auth_package_middleware
    middleware_result = await auth_package_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result


async def razorpay_integration_razorpay_integration_group_dependency(
    request: Request,
) -> Dict[str, Any]:
    """
    Dependency function for middleware group: razorpay_integration_razorpay_integration_group
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute razorpay_integration_middleware
    middleware_result = await razorpay_integration_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result


async def default_dependency(request: Request) -> Dict[str, Any]:
    """
    Dependency function for middleware group: default
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute cors_middleware
    middleware_result = await cors_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result
