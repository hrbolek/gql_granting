from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ProgramLevelTypeModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ProgramLevelTypeService(BaseService[IDLoader[ProgramLevelTypeModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ProgramLevelTypeModel]:
        return ctx.loaders.ProgramLevelTypeModel
