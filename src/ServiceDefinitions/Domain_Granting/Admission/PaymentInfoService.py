from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import PaymentInfoModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class PaymentInfoService(BaseService[IDLoader[PaymentInfoModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[PaymentInfoModel]:
        return ctx.loaders.PaymentInfoModel
