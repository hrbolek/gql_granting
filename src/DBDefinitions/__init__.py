import os

import sqlalchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine

from .BaseModel import BaseModel, IDType, UUIDColumn, UUIDFKey
from .Domain_Granting.Admission import (
    AdmissionModel,
    PaymentInfoModel,
    PaymentModel,
)
from .Domain_Granting.Plan import (
    ClassificationPlanModel,
    PlanItemFacilityModel,
    PlanItemGroupModel,
    PlanItemModel,
    PlanItemTeacherModel,
    PlanModel,
)
from .Domain_Granting.Program import (
    ClassificationLevelModel,
    ClassificationModel,
    ClassificationTypeModel,
    LessonModel,
    LessonTypeModel,
    ProgramFormTypeModel,
    ProgramLanguageTypeModel,
    ProgramLevelTypeModel,
    ProgramModel,
    ProgramTitleTypeModel,
    ProgramTypeModel,
    SemesterModel,
    SubjectModel,
    TopicModel,
)
from .Domain_Granting.Student import (
    ProgramStudentDocumentModel,
    ProgramStudentMessageModel,
    ProgramStudentModel,
)


dbInitIsDone = False


def startSyncEngine(connectionstring=None) -> Session:
    if connectionstring is None:
        connectionstring = ComposeConnectionString()
    syncEngine = create_engine(connectionstring)
    sessionMaker = sessionmaker(syncEngine, expire_on_commit=False)
    assert dbInitIsDone == True, "Seems DB has not been initialized"
    return sessionMaker


async def startEngine(connectionstring=None, makeDrop=False, makeUp=True) -> AsyncSession:
    """Provede nezbytne ukony a vrati asynchronni SessionMaker"""
    if connectionstring is None:
        connectionstring = ComposeConnectionString()
    global dbInitIsDone

    asyncEngine = create_async_engine(connectionstring, pool_pre_ping=True)

    async with asyncEngine.begin() as conn:
        if makeDrop:
            await conn.run_sync(BaseModel.metadata.drop_all)
            print("BaseModel.metadata.drop_all finished")
        if makeUp:
            try:
                await conn.run_sync(BaseModel.metadata.create_all)
                print("BaseModel.metadata.create_all finished")
            except sqlalchemy.exc.NoReferencedTableError as e:
                print(e)
                print("Unable automaticaly create tables")
                return None

    async_sessionMaker = sessionmaker(
        asyncEngine, expire_on_commit=False, class_=AsyncSession
    )
    dbInitIsDone = True
    return async_sessionMaker


def ComposeConnectionString():
    """Odvozuje connectionString z promennych prostredi (nebo z Docker Envs, coz je fakticky totez).
    Lze predelat na napr. konfiguracni file.
    """
    user = os.environ.get("POSTGRES_USER", "postgres")
    password = os.environ.get("POSTGRES_PASSWORD", "example")
    database = os.environ.get("POSTGRES_DB", "data")
    hostWithPort = os.environ.get("POSTGRES_HOST", "localhost:5432")

    driver = "postgresql+asyncpg"  # "postgresql+psycopg2"
    connectionstring = f"{driver}://{user}:{password}@{hostWithPort}/{database}"
    connectionstring = os.environ.get("CONNECTION_STRING", connectionstring)

    return connectionstring


__all__ = [
    'BaseModel', 'IDType', 'UUIDColumn', 'UUIDFKey',
    'AdmissionModel', 'PaymentInfoModel', 'PaymentModel',
    'ClassificationPlanModel', 'PlanItemFacilityModel', 'PlanItemGroupModel',
    'PlanItemModel', 'PlanItemTeacherModel', 'PlanModel',
    'ClassificationLevelModel', 'ClassificationModel', 'ClassificationTypeModel',
    'LessonModel', 'LessonTypeModel', 'ProgramFormTypeModel',
    'ProgramLanguageTypeModel', 'ProgramLevelTypeModel', 'ProgramModel',
    'ProgramTitleTypeModel', 'ProgramTypeModel', 'SemesterModel',
    'SubjectModel', 'TopicModel',
    'ProgramStudentDocumentModel', 'ProgramStudentMessageModel', 'ProgramStudentModel',
    'startEngine', 'startSyncEngine', 'ComposeConnectionString',
]
