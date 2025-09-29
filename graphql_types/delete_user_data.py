from fastapi import FastAPI
import strawberry
from graphql_types.user_data import User
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from config.settings import AsyncSessionLocal
from strawberry.types import Info
from config.settings import AsyncSessionLocal, acquire_session
from schemas.user_data import UserDataInput


@strawberry.type
class Mutation:
    @strawberry.field
    def delete_user_data(self, user_name: str) -> List[User]:
        with acquire_session() as session:
            return User.delete_user_info(session=session, user_name=user_name)