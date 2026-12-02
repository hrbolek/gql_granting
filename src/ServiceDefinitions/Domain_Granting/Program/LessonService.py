from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import LessonModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class LessonService(BaseService[IDLoader[LessonModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[LessonModel]:
        return ctx.loaders.LessonModel
