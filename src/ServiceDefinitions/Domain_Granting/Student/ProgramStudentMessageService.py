from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ProgramStudentMessageModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ProgramStudentMessageService(BaseService[IDLoader[ProgramStudentMessageModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ProgramStudentMessageModel]:
        return ctx.loaders.ProgramStudentMessageModel
