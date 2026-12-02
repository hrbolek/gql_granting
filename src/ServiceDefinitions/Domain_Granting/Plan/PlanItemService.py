from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import PlanItemModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class PlanItemService(BaseService[IDLoader[PlanItemModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[PlanItemModel]:
        return ctx.loaders.PlanItemModel
