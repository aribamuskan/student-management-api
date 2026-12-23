from pydantic import BaseModel, EmailStr, Field, ConfigDict


class StudentCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    email: EmailStr

    age: int = Field(gt=0, le=100)

    course: str = Field(min_length=2, max_length=100)

    marks: float = Field(ge=0, le=100)


class StudentUpdate(BaseModel):

    name: str | None = Field(default=None, min_length=2, max_length=100)

    email: EmailStr | None = None

    age: int | None = Field(default=None, gt=0, le=100)

    course: str | None = Field(default=None, min_length=2, max_length=100)

    marks: float | None = Field(default=None, ge=0, le=100)

    is_active: bool | None = None


class StudentResponse(BaseModel):

    id: int
    name: str
    email: str
    age: int
    course: str
    marks: float
    is_active: bool

    model_config = ConfigDict(from_attributes=True)