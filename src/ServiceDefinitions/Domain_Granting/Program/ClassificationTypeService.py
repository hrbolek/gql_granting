from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ClassificationTypeModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ClassificationTypeService(BaseService[IDLoader[ClassificationTypeModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ClassificationTypeModel]:
        return ctx.loaders.ClassificationTypeModel
