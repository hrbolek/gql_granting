from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import PlanModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class PlanService(BaseService[IDLoader[PlanModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[PlanModel]:
        return ctx.loaders.PlanModel
