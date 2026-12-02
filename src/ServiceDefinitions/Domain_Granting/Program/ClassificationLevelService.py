from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ClassificationLevelModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ClassificationLevelService(BaseService[IDLoader[ClassificationLevelModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ClassificationLevelModel]:
        return ctx.loaders.ClassificationLevelModel
