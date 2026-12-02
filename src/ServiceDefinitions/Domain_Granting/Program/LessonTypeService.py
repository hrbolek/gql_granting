from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import LessonTypeModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class LessonTypeService(BaseService[IDLoader[LessonTypeModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[LessonTypeModel]:
        return ctx.loaders.LessonTypeModel
