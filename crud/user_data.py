from sqlalchemy import select, insert, update, delete
from models.user_model import User
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.user_data import UserDataInput
from sqlalchemy.orm import Session

async def get_user_data(session: AsyncSession) -> List[User]:
    query = select(User)
    result = await session.execute(query)
    return result.scalars().all()

def create_user_data(session: Session, user_input: UserDataInput) -> List[User]:
    query = insert(User).values(user_input.__dict__).returning(User)
    result = session.execute(query)
    return result.scalars().all()

def update_user_data(session: Session, user_input: UserDataInput) -> List[User]:
    query = update(User).where(User.name==user_input.name).values(
        name=user_input.name,
        email=user_input.email,
        address=user_input.address,
    ).returning(User)
    result = session.execute(query)
    return result.scalars().all()

def delete_user_data(session: Session, user_name: str) -> List[User]:
    query = delete(User).where(User.name==user_name).returning(User)
    result = session.execute(query)
    return result.scalars().all()
