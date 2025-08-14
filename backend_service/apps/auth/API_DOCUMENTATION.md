# User Signup API Documentation

## Endpoint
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
