from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ProgramStudentDocumentModel
from src.ServiceDefinitions.BaseService import BaseService
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ProgramStudentDocumentService(BaseService[IDLoader[ProgramStudentDocumentModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ProgramStudentDocumentModel]:
        return ctx.loaders.ProgramStudentDocumentModel
