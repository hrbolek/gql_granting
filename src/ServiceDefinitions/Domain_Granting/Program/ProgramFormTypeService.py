from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ProgramFormTypeModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ProgramFormTypeService(BaseService[IDLoader[ProgramFormTypeModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ProgramFormTypeModel]:
        return ctx.loaders.ProgramFormTypeModel
