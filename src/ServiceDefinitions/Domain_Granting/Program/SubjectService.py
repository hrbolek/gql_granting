from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import SubjectModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class SubjectService(BaseService[IDLoader[SubjectModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[SubjectModel]:
        return ctx.loaders.SubjectModel
