from sqlmodel import create_engine, SQLModel, Session,Field

class Roles(SQLModel):
    __tablename__ = "roles"
    id: int | None = Field(default=None, primary_key=True)
    name: str
    description: str 


sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True)

