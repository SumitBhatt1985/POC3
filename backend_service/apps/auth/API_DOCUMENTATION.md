# Authentication API Documentation

## Table of Contents
1. [User Signup API](#user-signup-api)
2. [User Login API](#user-login-api)
3. [User Logout API](#user-logout-api)

---

## User Signup API

### Endpoint
```
POST /auth/signup/
```

## Description
Creates a new user account with required credentials and additional profile fields.

## Request Headers
| Key           | Value                | Required |
|---------------|----------------------|----------|
| `Content-Type`| `application/json`   | Yes      |
| `Accept`      | `application/json`   | Yes      |

## Request Body
```json
{
  "username": "john.doe",
  "password": "StrongPassw0rd!",
  "confirm_password": "StrongPassw0rd!",
  "rank": "Officer1",
  "email": "john.doe@example.com",
  "unitname": "IGD",
  "mobileNo": "+919595422695",
  "personalNo": "+919863758455",
  "designation": "sr eng",
  "phoneNo": "+95867816686",
  "status": true
}
```

## Field Details
| Field         | Type     | Required | Description |
|---------------|----------|----------|-------------|
| `username`    | string   | Yes      | Unique user ID. |
| `password`    | string   | Yes      | User password (must meet password validators). |
| `confirm_password` | string | Yes  | Must match password. |
| `rank`        | string   | Yes      | User rank/position. |
| `email`       | string   | Yes      | User's email address (must be unique). |
| `unitname`    | string   | Yes      | Unit name of the user. |
| `mobileNo`    | string   | Yes      | Mobile number of the user. |
| `personalNo`  | string   | Yes      | Personal number of the user. |
| `designation` | string   | Yes      | Designation of the user. |
| `phoneNo`     | string   | Yes      | Phone number of the user. |
| `status`      | boolean  | No       | User status (default: true). |

## Response

### Success (201 Created)
```json
{
  "userId": "b7321e24-5f87-4a02-a04a-6dbb9c39b7d5",
  "username": "john.doe",
  "rank": "Officer1",
  "email": "john.doe@example.com",
  "unitname": "IGD",
  "mobileNo": "+919595422695",
  "personalNo": "+919863758455",
  "designation": "sr eng",
  "phoneNo": "+95867816686",
  "status": "ACTIVE",
  "message": "User created successfully."
}
```

### Error Responses
| HTTP Code | Example Response | Meaning |
|-----------|------------------|---------|
| 400 | `{ "errors": [{"field":"password","message":"Passwords do not match","code":"password_mismatch"}]}` | Validation error |
| 400 | `{ "errors": [{"field":"email","message":"Invalid email format","code":"validation_error"}]}` | Invalid email |
| 409 | `{ "errors": [{"field":"username","message":"Username already exists","code":"username_conflict"}]}` | Duplicate username |
| 409 | `{ "errors": [{"field":"email","message":"Email already registered","code":"email_conflict"}]}` | Duplicate email |
| 500 | `{ "error": "Internal server error" }` | Unexpected backend error |

## Usage Example

### cURL
```bash
curl -X POST http://localhost:8000/auth/signup/ \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "username": "john.doe",
    "password": "StrongPassw0rd!",
    "confirm_password": "StrongPassw0rd!",
    "rank": "Officer1",
    "email": "john.doe@example.com",
    "unitname": "IGD",
    "mobileNo": "+919595422695",
    "personalNo": "+919863758455",
    "designation": "sr eng",
    "phoneNo": "+95867816686"
  }'
```

### Python requests
```python
import requests

url = "http://localhost:8000/auth/signup/"
data = {
  "username": "john.doe",
  "password": "StrongPassw0rd!",
  "confirm_password": "StrongPassw0rd!",
  "rank": "Officer1",
  "email": "john.doe@example.com",
  "unitname": "IGD",
  "mobileNo": "+919595422695",
  "personalNo": "+919863758455",
  "designation": "sr eng",
  "phoneNo": "+95867816686"
}

response = requests.post(url, json=data)
print(response.json())
```

## Notes
- All string fields are validated for proper format
- Username and email must be unique across all users
- Phone numbers are validated for proper format (10-15 digits)
- The API uses UUID for user IDs for better security
- Status field defaults to `true` (ACTIVE) if not provided

---

## User Login API

### Endpoint
```
POST /auth/login/
```

### Description
Authenticates a user using username/email and password, returning JWT tokens for subsequent API requests.

### Request Headers
| Key           | Value                | Required |
|---------------|----------------------|----------|
| `Content-Type`| `application/json`   | Yes      |
| `Accept`      | `application/json`   | Yes      |

### Request Body
| Field      | Type   | Required | Validation | Description |
|------------|--------|----------|------------|-------------|
| `username` | string | Yes      | Non-empty, can be username or email | Username or email address |
| `password` | string | Yes      | Non-empty  | User password |

### Response

#### Success (200 OK)
```json
{
  "data": {
    "user": {
      "user_id": "550e8400-e29b-41d4-a716-446655440000",
      "username": "john.doe",
      "email": "john.doe@example.com",
      "rank": "Officer1",
      "unitname": "IGD",
      "designation": "Inspector",
      "status": "ACTIVE"
    },
    "tokens": {
      "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
      "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
    }
  },
  "message": "Login successful"
}
```

#### Error Responses
| HTTP Code | Example Response | Meaning |
|-----------|------------------|---------|
| 400 | `{ "errors": [{"field":"username","message":"This field is required","code":"required"}] }` | Missing required field |
| 401 | `{ "errors": [{"field":"__all__","message":"Invalid credentials","code":"invalid"}] }` | Wrong username/email or password |
| 401 | `{ "errors": [{"field":"__all__","message":"User account is disabled","code":"invalid"}] }` | Account is disabled |
| 401 | `{ "errors": [{"field":"__all__","message":"User account is inactive","code":"invalid"}] }` | Account is inactive |
| 405 | `{ "detail": "Method not allowed." }` | HTTP method not supported |
| 500 | `{ "error": "An error occurred during login." }` | Unexpected backend error |

### Usage Example

#### cURL
```bash
curl -X POST http://localhost:8000/auth/login/ \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "username": "john.doe",
    "password": "StrongPassw0rd!"
  }'
```

#### Python requests
```python
import requests

url = "http://localhost:8000/auth/login/"
data = {
    "username": "john.doe",
    "password": "StrongPassw0rd!"
}

response = requests.post(url, json=data)
user_data = response.json()

# Store tokens for subsequent requests
access_token = user_data['data']['tokens']['access']
refresh_token = user_data['data']['tokens']['refresh']
```

#### JavaScript (fetch)
```javascript
fetch('http://localhost:8000/auth/login/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    username: 'john.doe',
    password: 'StrongPassw0rd!'
  })
})
.then(response => response.json())
.then(data => {
  // Store tokens for subsequent requests
  const accessToken = data.data.tokens.access;
  const refreshToken = data.data.tokens.refresh;
  localStorage.setItem('access_token', accessToken);
  localStorage.setItem('refresh_token', refreshToken);
});
```

### Notes
- Accepts both username and email for login (determined by presence of '@' character)
- Returns both access and refresh JWT tokens
- Access tokens expire in 1 hour (configurable)
- Refresh tokens expire in 1 day (configurable)
- Only active users can login (status must be true and is_active must be true)
- Use access token in Authorization header: `Bearer <access_token>`
- Use refresh token to get new access tokens when they expire

---

## User Logout API

### Endpoint
```
POST /auth/logout/
```

### Description
Logs out the current authenticated user by invalidating their session and/or token.

### Authentication
This endpoint requires authentication. The user must be logged in.

### Request Headers
| Key           | Value                | Required |
|---------------|----------------------|----------|
| `Authorization` | `Token <token>` or `Bearer <token>` | Yes      |
| `Content-Type`| `application/json`   | Yes      |
| `Accept`      | `application/json`   | Yes      |

### Request Body
No request body required.

### Response

#### Success (200 OK)
```json
{
  "message": "Successfully logged out."
}
```

#### Error Responses
| HTTP Code | Example Response | Meaning |
|-----------|------------------|---------|
| 401 | `{ "detail": "Authentication credentials were not provided." }` | User not authenticated |
| 401 | `{ "detail": "Invalid token." }` | Invalid or expired token |
| 405 | `{ "detail": "Method not allowed." }` | HTTP method not supported |
| 500 | `{ "error": "An error occurred during logout." }` | Unexpected backend error |

### Usage Example

#### cURL
```bash
curl -X POST http://localhost:8000/auth/logout/ \
  -H "Authorization: Token your-auth-token-here" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json"
```

#### Python requests
```python
import requests

url = "http://localhost:8000/auth/logout/"
headers = {
    "Authorization": "Token your-auth-token-here",
    "Content-Type": "application/json"
}

response = requests.post(url, headers=headers)
print(response.json())
```

#### JavaScript (fetch)
```javascript
fetch('http://localhost:8000/auth/logout/', {
  method: 'POST',
  headers: {
    'Authorization': 'Token your-auth-token-here',
    'Content-Type': 'application/json',
  },
})
.then(response => response.json())
.then(data => console.log(data));
```

### Notes
- Only authenticated users can access this endpoint
- After successful logout, the user's token/session will be invalidated
- The endpoint only accepts POST requests
- No additional data needs to be sent in the request body
- The logout process clears both token and session authentication
