from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ClassificationPlanModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ClassificationPlanService(BaseService[IDLoader[ClassificationPlanModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ClassificationPlanModel]:
        return ctx.loaders.ClassificationPlanModel
