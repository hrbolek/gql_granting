from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import TopicModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class TopicService(BaseService[IDLoader[TopicModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[TopicModel]:
        return ctx.loaders.TopicModel
