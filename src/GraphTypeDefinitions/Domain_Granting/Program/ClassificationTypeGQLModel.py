import asyncio
import dataclasses
import datetime
import typing
import strawberry

from uoishelpers.gqlpermissions import (
    OnlyForAuthentized,
    SimpleInsertPermission, 
    SimpleUpdatePermission, 
    SimpleDeletePermission
)    
from uoishelpers.resolvers import (
    getLoadersFromInfo, 
    createInputs,

    InsertError, 
    Insert, 
    UpdateError, 
    Update, 
    DeleteError, 
    Delete,

    PageResolver,
    VectorResolver,
    ScalarResolver
)
from uoishelpers.gqlpermissions.LoadDataExtension import LoadDataExtension
from uoishelpers.gqlpermissions.RbacProviderExtension import RbacProviderExtension
from uoishelpers.gqlpermissions.UserRoleProviderExtension import UserRoleProviderExtension
from uoishelpers.gqlpermissions.UserAccessControlExtension import UserAccessControlExtension
from uoishelpers.gqlpermissions.UserAbsoluteAccessControlExtension import UserAbsoluteAccessControlExtension

from src.GraphTypeDefinitions.BaseGQLModel import BaseGQLModel, IDType
from ...ApplicationInfo import ApplicationInfo



@strawberry.federation.type(
    keys=["id"],
    description="Classification type"
)
class ClassificationTypeGQLModel(BaseGQLModel):
    @classmethod
    def getLoader(cls, info: ApplicationInfo):
        return getLoadersFromInfo(info).ClassificationTypeModel
    
    name: typing.Optional[str] = strawberry.field(
        default=None,
        description="the name",
        permission_classes=[
            OnlyForAuthentized
        ]
    )    
    
    name_en: typing.Optional[str] = strawberry.field(
        default=None,
        description="the name",
        permission_classes=[
            OnlyForAuthentized
        ]
    )    
    

@strawberry.interface(description="base queries")
class ClassificationTypeQueries:
    @strawberry.field(
        description="get classification type by id",
        permission_classes=[
            OnlyForAuthentized
        ]
    )
    async def classificationType_by_id(self, info: ApplicationInfo, id: IDType) -> ClassificationTypeGQLModel:
        return await ClassificationTypeGQLModel.resolve_reference(info=info, id=id)

@strawberry.input(description="")
class ClassificationTypeInsertGQLModel:
    name: typing.Optional[str] = strawberry.field(
        description="name of the classification",
        default=None
    )
    name_en: typing.Optional[str] = strawberry.field(
        description="name of the classification",
        default=None
    )    
    name: typing.Optional[str] = strawberry.field(
        description="name of the classification",
        default=None
    )    
    id: typing.Optional[IDType] = strawberry.field(
        description="optional client generated primary key",
        default=None
    )

@strawberry.input(description="")
class ClassificationTypeUpdateGQLModel:
    id: IDType = strawberry.field(
        description="primary key"
    )
    lastchange: datetime.datetime = strawberry.field(
        description="time stamp for concurent updates"
    )
    name: typing.Optional[str] = strawberry.field(
        description="name of the classification",
        default=strawberry.UNSET
    )
    name_en: typing.Optional[str] = strawberry.field(
        description="name of the classification",
        default=strawberry.UNSET
    )    
    name: typing.Optional[str] = strawberry.field(
        description="name of the classification",
        default=strawberry.UNSET
    )    

@strawberry.input(description="")
class ClassificationTypeDeleteGQLModel:
    id: IDType = strawberry.field(
        description="primary key"
    )
    lastchange: datetime.datetime = strawberry.field(
        description="time stamp for concurent updates"
    )

@strawberry.interface(
    description="base ClassificationType mutations"
)
class ClassificationTypeMutations:
    @strawberry.mutation(
        description="",
        permission_classes=[
            OnlyForAuthentized
        ],
        extensions=[
            UserAbsoluteAccessControlExtension[InsertError, ClassificationTypeGQLModel](
                roles=[
                    # "administrátor", 
                    "superadmin"
                ]
            ),
            # UserAccessControlExtension[InsertError, ClassificationTypeGQLModel](roles=["administrátor", "personalista"]),
            # UserRoleProviderExtension[InsertError, ClassificationTypeGQLModel](),
            # RbacProviderExtension[InsertError, ClassificationTypeGQLModel](),
            # LoadDataExtension[InsertError, ClassificationTypeGQLModel]()
        ]
    )
    async def classification_type_insert(
        self,
        info: ApplicationInfo,
        classification_level: ClassificationTypeInsertGQLModel,
        user_roles: typing.List[dict],
        # rbacobject_id: IDType,
        # db_row: typing.Any
    ) -> typing.Union[InsertError[ClassificationTypeGQLModel], ClassificationTypeGQLModel]:
        service = info.ServiceCtx.Services.ClassificationTypeService
        result = await service.ExecuteServiceMethod(
            service.InsertEntity(ctx=info.ServiceCtx, entity=classification_level, info=info),
            Error=service.CreateErrorCallback(ErrorClass=InsertError[ClassificationTypeGQLModel], code='00000000-0000-4000-8000-000000000001', location='classification_level_insert', _input=classification_level),
            OK=lambda row: ClassificationTypeGQLModel.resolve_reference(info=info, id=row.id),
        )
        return result
    
    @strawberry.mutation(
        description="",
        permission_classes=[
            OnlyForAuthentized
        ],
        extensions=[
            UserAbsoluteAccessControlExtension[UpdateError, ClassificationTypeGQLModel](
                roles=[
                    # "administrátor", 
                    "superadmin"
                ]
            ),
            # UserAccessControlExtension[UpdateError, ClassificationTypeGQLModel](roles=["administrátor", "personalista"]),
            # UserRoleProviderExtension[UpdateError, ClassificationTypeGQLModel](),
            # RbacProviderExtension[UpdateError, ClassificationTypeGQLModel](),
            # LoadDataExtension[UpdateError, ClassificationTypeGQLModel]()
        ]
    )
    async def classification_type_update(
        self,
        info: ApplicationInfo,
        classification_type: ClassificationTypeUpdateGQLModel,
        user_roles: typing.List[dict],
        # rbacobject_id: IDType,
        # db_row: typing.Any
    ) -> typing.Union[UpdateError[ClassificationTypeGQLModel], ClassificationTypeGQLModel]:
        service = info.ServiceCtx.Services.ClassificationTypeService
        result = await service.ExecuteServiceMethod(
            service.UpdateEntity(ctx=info.ServiceCtx, entity=classification_type),
            Error=service.CreateErrorCallback(ErrorClass=UpdateError[ClassificationTypeGQLModel], code='00000000-0000-4000-8000-000000000002', location='classification_type_update', _input=classification_type),
            OK=ClassificationTypeGQLModel.from_dataclass,
        )
        return result
    
    @strawberry.mutation(
        description="",
        permission_classes=[
            OnlyForAuthentized
        ],
        extensions=[
            UserAbsoluteAccessControlExtension[DeleteError, ClassificationTypeGQLModel](
                roles=[
                    # "administrátor", 
                    "superadmin"
                ]
            ),
            # UserAccessControlExtension[DeleteError, ClassificationTypeGQLModel](roles=["administrátor", "personalista"]),
            # UserRoleProviderExtension[DeleteError, ClassificationTypeGQLModel](),
            # RbacProviderExtension[DeleteError, ClassificationTypeGQLModel](),
            # LoadDataExtension[DeleteError, ClassificationTypeGQLModel]()
        ]
    )
    async def classification_type_delete(
        self,
        info: ApplicationInfo,
        classification_type: ClassificationTypeUpdateGQLModel,
        user_roles: typing.List[dict],
        # rbacobject_id: IDType,
        # db_row: typing.Any
    ) -> typing.Optional[DeleteError[ClassificationTypeGQLModel]]:
        service = info.ServiceCtx.Services.ClassificationTypeService
        result = await service.ExecuteServiceMethod(
            service.DeleteEntity(ctx=info.ServiceCtx, entity=classification_type),
            Error=service.CreateErrorCallback(ErrorClass=DeleteError[ClassificationTypeGQLModel], code='00000000-0000-4000-8000-000000000003', location='classification_type_delete', _input=classification_type),
            OK=lambda result: None,
        )
        return result