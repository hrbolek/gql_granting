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
    description="Classification level aka 'A', 'B', ..."
)
class ClassificationLevelGQLModel(BaseGQLModel):
    @classmethod
    def getLoader(cls, info: ApplicationInfo):
        return getLoadersFromInfo(info).ClassificationLevelModel
    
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
    
    ordervalue: typing.Optional[int] = strawberry.field(
        default=None,
        description="to make the name convertible to number",
        permission_classes=[
            OnlyForAuthentized
        ]
    )    

@strawberry.interface(description="base queries")
class ClassificationLevelQueries:
    @strawberry.field(
        description="get classification level by id",
        permission_classes=[
            OnlyForAuthentized
        ]
    )
    async def classification_level_by_id(self, info: ApplicationInfo, id: IDType) -> ClassificationLevelGQLModel:
        return await ClassificationLevelGQLModel.resolve_reference(info=info, id=id)

from uoishelpers.resolvers import InputModelMixin
@strawberry.input(description="")
class ClassificationLevelInsertGQLModel(InputModelMixin):
    getLoader = ClassificationLevelGQLModel.getLoader
    name: typing.Optional[str] = strawberry.field(
        description="name of the classification",
        default=None
    )
    name_en: typing.Optional[str] = strawberry.field(
        description="name of the classification",
        default=None
    )    
    ordervalue: typing.Optional[int] = strawberry.field(
        description="to make the name convertible to number",
        default=None
    )    
    id: typing.Optional[IDType] = strawberry.field(
        description="optional client generated primary key",
        default=None
    )

@strawberry.input(description="")
class ClassificationLevelUpdateGQLModel:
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
    ordervalue: typing.Optional[int] = strawberry.field(
        description="to make the name convertible to number",
        default=strawberry.UNSET
    )    

@strawberry.input(description="")
class ClassificationLevelDeleteGQLModel:
    id: IDType = strawberry.field(
        description="primary key"
    )
    lastchange: datetime.datetime = strawberry.field(
        description="time stamp for concurent updates"
    )

@strawberry.interface(
    description="base ClassificationLevel mutations"
)
class ClassificationLevelMutations:
    @strawberry.mutation(
        description="",
        permission_classes=[
            OnlyForAuthentized
        ],
        extensions=[
            UserAbsoluteAccessControlExtension[InsertError, ClassificationLevelGQLModel](
                roles=[
                    # "administrátor", 
                    "superadmin"
                ]
            ),
            # UserAccessControlExtension[InsertError, ClassificationLevelGQLModel](
            #     roles=[
            #         # "administrátor", 
            #         "studijní administrátor"
            #     ]
            # ),
            # UserRoleProviderExtension[InsertError, ClassificationLevelGQLModel](),
            # RbacProviderExtension[InsertError, ClassificationLevelGQLModel](),
            # LoadDataExtension[InsertError, ClassificationLevelGQLModel]()
        ]
    )
    async def classification_level_insert(
        self,
        info: ApplicationInfo,
        classification_level: ClassificationLevelInsertGQLModel,
        user_roles: typing.List[dict],
        # rbacobject_id: IDType,
        # db_row: typing.Any
    ) -> typing.Union[InsertError[ClassificationLevelGQLModel], ClassificationLevelGQLModel]:
        service = info.ServiceCtx.Services.ClassificationLevelService
        result = await service.ExecuteServiceMethod(
            service.InsertEntity(ctx=info.ServiceCtx, entity=classification_level, info=info),
            Error=service.CreateErrorCallback(ErrorClass=InsertError[ClassificationLevelGQLModel], code='00000000-0000-4000-8000-000000000001', location='classification_level_insert', _input=classification_level),
            OK=lambda row: ClassificationLevelGQLModel.resolve_reference(info=info, id=row.id),
        )
        return result
    
    @strawberry.mutation(
        description="",
        permission_classes=[
            OnlyForAuthentized
        ],
        extensions=[
            UserAbsoluteAccessControlExtension[InsertError, ClassificationLevelGQLModel](
                roles=[
                    # "administrátor", 
                    "superadmin"
                ]
            ),
            # UserAccessControlExtension[UpdateError, ClassificationLevelGQLModel](
            #     roles=[
            #         # "administrátor", 
            #         "studijní administrátor"
            #     ]
            # ),
            # UserRoleProviderExtension[UpdateError, ClassificationLevelGQLModel](),
            # RbacProviderExtension[UpdateError, ClassificationLevelGQLModel](),
            # LoadDataExtension[UpdateError, ClassificationLevelGQLModel]()
        ]
    )
    async def classification_level_update(
        self,
        info: ApplicationInfo,
        classification_level: ClassificationLevelUpdateGQLModel,
        user_roles: typing.List[dict],
        # rbacobject_id: IDType,
        # db_row: typing.Any
    ) -> typing.Union[UpdateError[ClassificationLevelGQLModel], ClassificationLevelGQLModel]:
        service = info.ServiceCtx.Services.ClassificationLevelService
        result = await service.ExecuteServiceMethod(
            service.UpdateEntity(ctx=info.ServiceCtx, entity=classification_level),
            Error=service.CreateErrorCallback(ErrorClass=UpdateError[ClassificationLevelGQLModel], code='00000000-0000-4000-8000-000000000002', location='classification_level_update', _input=classification_level),
            OK=ClassificationLevelGQLModel.from_dataclass,
        )
        return result
    
    @strawberry.mutation(
        description="",
        permission_classes=[
            OnlyForAuthentized
        ],
        extensions=[
            UserAbsoluteAccessControlExtension[InsertError, ClassificationLevelGQLModel](
                roles=[
                    # "administrátor", 
                    "superadmin"
                ]
            ),
            # UserAccessControlExtension[DeleteError, ClassificationLevelGQLModel](
            #     roles=[
            #         "studijní administrátor", 
            #         # "personalista"
            #     ]
            # ),
            # UserRoleProviderExtension[DeleteError, ClassificationLevelGQLModel](),
            # RbacProviderExtension[DeleteError, ClassificationLevelGQLModel](),
            # LoadDataExtension[DeleteError, ClassificationLevelGQLModel]()
        ]
    )
    async def classification_level_delete(
        self,
        info: ApplicationInfo,
        classification_level: ClassificationLevelUpdateGQLModel,
        user_roles: typing.List[dict],
        # rbacobject_id: IDType,
        # db_row: typing.Any
    ) -> typing.Optional[DeleteError[ClassificationLevelGQLModel]]:
        service = info.ServiceCtx.Services.ClassificationLevelService
        result = await service.ExecuteServiceMethod(
            service.DeleteEntity(ctx=info.ServiceCtx, entity=classification_level),
            Error=service.CreateErrorCallback(ErrorClass=DeleteError[ClassificationLevelGQLModel], code='00000000-0000-4000-8000-000000000003', location='classification_level_delete', _input=classification_level),
            OK=lambda result: None,
        )
        return result