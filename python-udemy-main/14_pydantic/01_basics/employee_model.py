from typing import Optional
from pydantic import BaseModel, Field
import re

class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,    # this is this field is required
        min_length=3,
        max_length=50,
        description="Employee Name",
        examples="Hitesh Choudhary"
    )
    department: Optional[str] = 'General'
    salary: float = Field(
        ...,
        ge=10000   # greater than or equal to 10000
    )


class User(BaseModel):
    email: str = Field(...,regex=r'')   # this will validate email format when filled
    phone: str = Field(..., regex=r'')
    age: int = Field(
        ...,
        ge=0,
        le=150,
        description="Age in years",
    )
    discount: float = Field(
        ...,
        ge=0,
        le=100,
        description="Discount percentage"
    )


# The regex patterns in your code are currently empty (r''), but they would typically contain patterns like:

# Email: r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
# Phone: r'^\+?1?[-.\s]?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})$'