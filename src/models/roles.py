# from sqlalchemy import Column
# from sqlalchemy.dialects.postgresql import UUID
# from src.utils.constants import Role
# from src.db.database import Base
# from enum import Enum
# import uuid

# class Role(Base):
#     __tablename__ = "roles"

#     id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
#     role = Column(Enum(Role), nullable=False, default=Role.CUSTOMER)