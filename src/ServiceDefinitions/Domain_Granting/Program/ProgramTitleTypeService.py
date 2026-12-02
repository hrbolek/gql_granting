from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ProgramTitleTypeModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ProgramTitleTypeService(BaseService[IDLoader[ProgramTitleTypeModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ProgramTitleTypeModel]:
        return ctx.loaders.ProgramTitleTypeModel
