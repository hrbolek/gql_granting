from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import AdmissionModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class AdmissionService(BaseService[IDLoader[AdmissionModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[AdmissionModel]:
        return ctx.loaders.AdmissionModel
