from fastapi import FastAPI
import strawberry
from graphql_types.user_data import User
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from config.settings import AsyncSessionLocal, acquire_session
from strawberry.types import Info
from schemas.user_data import UserDataInput


@strawberry.type
class Mutation:
    @strawberry.field
    def create_user_data(self, user_input: UserDataInput) -> List[User]:
        with acquire_session() as session:
            return User.create_user_info(user_input=user_input, session=session)