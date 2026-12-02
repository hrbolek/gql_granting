from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ClassificationModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ClassificationService(BaseService[IDLoader[ClassificationModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ClassificationModel]:
        return ctx.loaders.ClassificationModel
