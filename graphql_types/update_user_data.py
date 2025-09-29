from fastapi import FastAPI
import strawberry
from graphql_types.user_data import User
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from config.settings import AsyncSessionLocal
from strawberry.types import Info
from schemas.user_data import UserDataInput
from config.settings import AsyncSessionLocal, acquire_session


@strawberry.type
class Mutation:
    @strawberry.field
    def update_user_data(self, user_input: UserDataInput) -> List[User]:
        with acquire_session() as session:
            return User.update_user_info(session=session, user_input=user_input)