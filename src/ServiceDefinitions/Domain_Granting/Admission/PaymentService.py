from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import PaymentModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class PaymentService(BaseService[IDLoader[PaymentModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[PaymentModel]:
        return ctx.loaders.PaymentModel
