from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ProgramLanguageTypeModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ProgramLanguageTypeService(BaseService[IDLoader[ProgramLanguageTypeModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ProgramLanguageTypeModel]:
        return ctx.loaders.ProgramLanguageTypeModel
