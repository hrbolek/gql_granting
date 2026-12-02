from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ProgramStudentModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ProgramStudentService(BaseService[IDLoader[ProgramStudentModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ProgramStudentModel]:
        return ctx.loaders.ProgramStudentModel
