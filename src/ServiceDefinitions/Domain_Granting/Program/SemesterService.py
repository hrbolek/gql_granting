from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import SemesterModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class SemesterService(BaseService[IDLoader[SemesterModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[SemesterModel]:
        return ctx.loaders.SemesterModel
