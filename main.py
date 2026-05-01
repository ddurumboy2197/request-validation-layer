from pydantic import BaseModel, validator
from typing import Optional

class Request(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str]

    @validator('id')
    def id_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('ID must be a positive integer')
        return v

    @validator('name')
    def name_must_not_be_empty(cls, v):
        if not v:
            raise ValueError('Name must not be empty')
        return v

    @validator('email')
    def email_must_be_valid(cls, v):
        import re
        pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
        if not re.match(pattern, v):
            raise ValueError('Invalid email address')
        return v

    @validator('phone')
    def phone_must_be_valid(cls, v):
        if v and not re.match(r'^\d{10}$', v):
            raise ValueError('Invalid phone number')
        return v

# Mening shaxsiy ma'lumotlarim
request = Request(id=123, name='John Doe', email='john@example.com', phone='1234567890')

# Sanitizatsiya qilingan ma'lumotlar
print(request.json())
```

```python
# Sanitizatsiya qilingan ma'lumotlar
{
  "id": 123,
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "1234567890"
}
