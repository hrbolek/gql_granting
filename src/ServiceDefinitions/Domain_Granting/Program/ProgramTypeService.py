from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ProgramTypeModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ProgramTypeService(BaseService[IDLoader[ProgramTypeModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ProgramTypeModel]:
        return ctx.loaders.ProgramTypeModel
