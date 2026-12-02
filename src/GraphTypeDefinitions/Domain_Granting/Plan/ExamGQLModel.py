import logging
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

EvaluationGQLModel = typing.Annotated["EvaluationGQLModel", strawberry.lazy(".EvaluationGQLModel")]
EvaluationInputFilter = typing.Annotated["EvaluationInputFilter", strawberry.lazy(".EvaluationGQLModel")]
StudyPlanGQLModel = typing.Annotated["StudyPlanGQLModel", strawberry.lazy(".StudyPlanGQLModel")]
ClassificationTypeGQLModel = typing.Annotated["ClassificationTypeGQLModel", strawberry.lazy("..Program.ClassificationTypeGQLModel")]

@createInputs
@dataclasses.dataclass
class ExamInputFilter:
    id: IDType
    parent_id: IDType
    name: str
    description: str
    min_score: int
    max_score: int



@strawberry.federation.type(
    keys=["id"],
    description="Exam definition"
)
class ExamGQLModel(BaseGQLModel):

    @classmethod
    def getLoader(cls, info: ApplicationInfo):
        return getLoadersFromInfo(info=info).ClassificationPlanModel
    
    # plan_id: typing.Optional[IDType] = strawberry.field(
    #     default=None,
    #     description="study plan which the exam belongs to",
    #     permission_classes=[
    #         OnlyForAuthentized
    #     ]
    # )

    path: typing.Optional[IDType] = strawberry.field(
        description="materialized path",
        permission_classes=[
            OnlyForAuthentized
        ],
        default=None
    )

    @strawberry.field(
        description="study plan which the exam belongs to",
        permission_classes=[
            OnlyForAuthentized
        ])
    async def plan_id(self, info: ApplicationInfo) -> typing.Optional[IDType]:
        from .StudyPlanGQLModel import StudyPlanGQLModel
        planLoader = StudyPlanGQLModel.getLoader(info)
        planRows = await planLoader.filter_by(exam_id=self.id)
        planRow = next(planRows, None)
        return planRow.id if planRow else None

    @strawberry.field(
        description="study plan which the exam belongs to",
        permission_classes=[
            OnlyForAuthentized
        ])
    async def plan(self, info: ApplicationInfo) -> typing.Optional["StudyPlanGQLModel"]:
        from .StudyPlanGQLModel import StudyPlanGQLModel
        planLoader = StudyPlanGQLModel.getLoader(info)
        planRows = await planLoader.filter_by(exam_id=self.id)
        planRow = next(planRows, None)
        return StudyPlanGQLModel.from_dataclass(planRow) if planRow else None

    name: typing.Optional[str] = strawberry.field(
        default=None,
        description="name of Exam, something like test 1",
        permission_classes=[
            OnlyForAuthentized
        ]
    )

    name_en: typing.Optional[str] = strawberry.field(
        default=None,
        description="English name of Exam, something like test 1",
        permission_classes=[
            OnlyForAuthentized
        ]
    )

    description: typing.Optional[str] = strawberry.field(
        default=None,
        description="extended description of exam conditions",
        permission_classes=[
            OnlyForAuthentized
        ]
    )

    description_en: typing.Optional[str] = strawberry.field(
        default=None,
        description="extended description of exam conditions",
        permission_classes=[
            OnlyForAuthentized
        ]
    )

    min_score: typing.Optional[int] = strawberry.field(
        default=None,
        description="defined minimum points to pass the exam",
        permission_classes=[
            OnlyForAuthentized
        ]
    )

    max_score: typing.Optional[int] = strawberry.field(
        default=None,
        description="defined maximum achievable points",
        permission_classes=[
            OnlyForAuthentized
        ]
    )

    type_id: typing.Optional[IDType] = strawberry.field(
        default=None,
        description="id of exam type",
        permission_classes=[
            OnlyForAuthentized
        ]
    )

    type_: typing.Optional[ClassificationTypeGQLModel] = strawberry.field(
        name="type",
        description="type of classification",
        permission_classes=[
            OnlyForAuthentized,

        ],
        resolver=ScalarResolver[ClassificationTypeGQLModel](fkey_field_name="type_id")
    )
    
    parent_id: typing.Optional[IDType] = strawberry.field(
        default=None,
        description="id of exam which is part",
        permission_classes=[
            OnlyForAuthentized
        ]
    )

    parent: typing.Optional["ExamGQLModel"] = strawberry.field(
        description="exam is part of exam",
        permission_classes=[
            OnlyForAuthentized
        ],
        resolver=ScalarResolver["ExamGQLModel"](fkey_field_name="parent_id")
    )

    parts: typing.List["ExamGQLModel"] = strawberry.field(
        description="exam parts",
        permission_classes=[
            OnlyForAuthentized
        ],
        resolver=VectorResolver["ExamGQLModel"](fkey_field_name="parent_id", whereType=ExamInputFilter)
    )

    evaluations: typing.List["EvaluationGQLModel"] = strawberry.field(
        description="evaluations of users during exams",
        permission_classes=[
            OnlyForAuthentized
        ],
        resolver=VectorResolver["EvaluationGQLModel"](fkey_field_name="exam_id", whereType=EvaluationInputFilter)
    )

@strawberry.interface(
    description=""
)
class ExamQuery:

    exam_by_id: typing.Optional[ExamGQLModel] = strawberry.field(
        description="Exam by it id",
        permission_classes=[
            OnlyForAuthentized
        ],
        resolver=ExamGQLModel.load_with_loader
    )

    exam_page: typing.List[ExamGQLModel] = strawberry.field(
        description="filtered exams",
        permission_classes=[
            OnlyForAuthentized
        ],
        resolver=PageResolver[ExamGQLModel](whereType=ExamInputFilter)
    )

from uoishelpers.resolvers import InputModelMixin, TreeInputStructureMixin

@strawberry.input(
    description="parameter for create"
)
class ExamInsertGQLModel(TreeInputStructureMixin):
    getLoader = ExamGQLModel.getLoader
    plan_id: typing.Optional[IDType] = strawberry.field(
        description="Identifier for the exam plan or schedule this exam belongs to.", 
        # default=None
    )   
    type_id: typing.Optional[IDType] = strawberry.field(
        description="Identifier for the exam type, which determines its category or format.", 
        # default=None
    )
    name: typing.Optional[str] = strawberry.field(
        description="The localized name of the exam.", 
        default=None
    )
    name_en: typing.Optional[str] = strawberry.field(
        description="The English name of the exam.", 
        default=None
    )
    description: typing.Optional[str] = strawberry.field(
        description="A detailed localized description of the exam.", 
        default=None
    )
    description_en: typing.Optional[str] = strawberry.field(
        description="A detailed description of the exam in English.", 
        default=None
    )
    min_score: typing.Optional[int] = strawberry.field(
        description="The minimum score required, used for passing or grading.", 
        default=None
    )
    max_score: typing.Optional[int] = strawberry.field(
        description="The maximum achievable score for the exam.", 
        default=None
    )
    parent_id: typing.Optional[IDType] = strawberry.field(
        description="Optional identifier for a parent exam, if applicable.", 
        default=None
    )
    id: typing.Optional[IDType] = strawberry.field(
        description="optional client generated primary key value", 
        default=None
    )
    parts: typing.Optional[typing.List["ExamInsertGQLModel"]] = strawberry.field(
        description="definition of conditions subparts of exam",
        default_factory=list
    )

    semester_id: strawberry.Private[IDType] = None
    createdby_id: strawberry.Private[IDType] = None
    path: strawberry.Private[str] = ""
    createdby_id: strawberry.Private["IDType"] = None
    rbacobject_id: strawberry.Private["IDType"] = None



@strawberry.input(
    description="parameter for update"
)
class ExamUpdateGQLModel:
    id: IDType = strawberry.field(
        description="id of the exam to update"
    )
    lastchange: datetime.datetime = strawberry.field(
        description="timestamp for concurent update"
    )
    name: typing.Optional[str] = strawberry.field(
        description="The localized name of the exam.", 
        default=strawberry.UNSET
    )
    name_en: typing.Optional[str] = strawberry.field(
        description="The English name of the exam.", 
        default=strawberry.UNSET
    )
    description: typing.Optional[str] = strawberry.field(
        description="A detailed localized description of the exam.", 
        default=strawberry.UNSET
    )
    description_en: typing.Optional[str] = strawberry.field(
        description="A detailed description of the exam in English.", 
        default=strawberry.UNSET
    )
    min_score: typing.Optional[int] = strawberry.field(
        description="The minimum score required, used for passing or grading.", 
        default=strawberry.UNSET
    )
    max_score: typing.Optional[int] = strawberry.field(
        description="The maximum achievable score for the exam.", 
        default=strawberry.UNSET
    )
    type_id: typing.Optional[IDType] = strawberry.field(
        description="Identifier for the exam type, which determines its category or format.", 
        default=strawberry.UNSET
    )
    # parent_id: typing.Optional[IDType] = strawberry.field(
    #     description="Optional identifier for a parent exam, if applicable.", 
    #     default=None
    # )
    # plan_id: typing.Optional[IDType] = strawberry.field(
    #     description="Identifier for the exam plan or schedule this exam belongs to.", default=None
    # )

@strawberry.input(
    description="parameter for delete"
)
class ExamDeleteGQLModel:
    id: IDType = strawberry.field(description="id of the exam to update")
    lastchange: datetime.datetime = strawberry.field(description="timestamp for concurent update")

@strawberry.interface(
    description=""
)
class ExamMutation:
    from .StudyPlanGQLModel import StudyPlanGQLModel
    @strawberry.mutation(
        description="inserts a new exam aka classification conditions",
        permission_classes=[
            OnlyForAuthentized
        ],
        extensions=[
            UserAccessControlExtension[InsertError, ExamGQLModel](
                roles=[
                    "studijní administrátor", 
                    "garant předmětu",
                    "garant programu",
                ]
            ),
            UserRoleProviderExtension[InsertError, ExamGQLModel](),
            RbacProviderExtension[InsertError, ExamGQLModel](),
            LoadDataExtension[InsertError, ExamGQLModel](
                primary_key_name="plan_id",
                getLoader=StudyPlanGQLModel.getLoader
            )
        ]
    )
    async def exam_insert(
        self, 
        info: ApplicationInfo, 
        exam: ExamInsertGQLModel,
        user_roles: typing.List[dict],
        rbacobject_id: IDType,
        db_row: typing.Any
    ) -> typing.Union[ExamGQLModel, InsertError[ExamGQLModel]]:
        from .StudyPlanGQLModel import StudyPlanGQLModel, StudyPlanUpdateGQLModel
        exam.rbacobject_id = rbacobject_id
        #TODO implement plan update to accept examid
        service = info.ServiceCtx.Services.ExamService
        result = await service.ExecuteServiceMethod(
            service.InsertEntity(ctx=info.ServiceCtx, entity=exam, info=info),
            Error=service.CreateErrorCallback(ErrorClass=InsertError[ExamGQLModel], code='00000000-0000-4000-8000-000000000001', location='exam_insert', _input=exam),
            OK=lambda row: ExamGQLModel.resolve_reference(info=info, id=row.id),
        )
        if hasattr(result, "failed"): return result
        
        if exam.plan_id is None:
            return result
        planRow = StudyPlanGQLModel.from_dataclass(db_row)
        planEntity = StudyPlanUpdateGQLModel(id=exam.plan_id, exam_id=result.id, lastchange=planRow.lastchange)
        planService = info.ServiceCtx.Services.PlanService
        planResult = await planService.ExecuteServiceMethod(
            planService.UpdateEntity(ctx=info.ServiceCtx, entity=planEntity),
            Error=planService.CreateErrorCallback(ErrorClass=UpdateError[StudyPlanGQLModel], code='00000000-0000-4000-8000-000000000002', location='exam_insert_plan_update', _input=planEntity),
            OK=StudyPlanGQLModel.from_dataclass,
        )
        if hasattr(planResult, "failed"):
            return InsertError[ExamGQLModel](
                msg=planResult.msg,
                _input=exam
            )
        logging.info(f"Exam insert result: \n{result}, \nplan update result: \n{planResult}") 
        return result
    
    @strawberry.mutation(
        description="updates an existing exam conditions",
        permission_classes=[
            OnlyForAuthentized
        ],
        extensions=[
            UserAccessControlExtension[UpdateError, ExamGQLModel](
                roles=[
                    "studijní administrátor", 
                    "garant předmětu",
                    "garant programu",
                ]
            ),
            UserRoleProviderExtension[UpdateError, ExamGQLModel](),
            RbacProviderExtension[UpdateError, ExamGQLModel](),
            # LoadDataExtension[UpdateError, ExamGQLModel](primary_key_name="parent_id")
            LoadDataExtension[UpdateError, ExamGQLModel]()
        ]
    )
    async def exam_update(
        self, 
        info: ApplicationInfo, 
        exam: ExamUpdateGQLModel,
        user_roles: typing.List[dict],
        rbacobject_id: IDType,
        db_row: typing.Any
    ) -> typing.Union[ExamGQLModel, UpdateError[ExamGQLModel]]:
        service = info.ServiceCtx.Services.ExamService
        result = await service.ExecuteServiceMethod(
            service.UpdateEntity(ctx=info.ServiceCtx, entity=exam),
            Error=service.CreateErrorCallback(ErrorClass=UpdateError[ExamGQLModel], code='00000000-0000-4000-8000-000000000002', location='exam_update', _input=exam),
            OK=ExamGQLModel.from_dataclass,
        )
        return result

    @strawberry.mutation(
        description="deletes an existing exam",
        permission_classes=[
            OnlyForAuthentized
        ],
        extensions=[
            UserAccessControlExtension[DeleteError, ExamGQLModel](
                roles=[
                    "studijní administrátor", 
                    "garant předmětu",
                    "garant programu",
                    # ""
                ]
            ),
            UserRoleProviderExtension[DeleteError, ExamGQLModel](),
            RbacProviderExtension[DeleteError, ExamGQLModel](),
            # LoadDataExtension[DeleteError, ExamGQLModel](primary_key_name="parent_id")
            LoadDataExtension[DeleteError, ExamGQLModel]()
        ]
    )
    async def exam_delete(
        self, 
        info: ApplicationInfo, 
        exam: ExamUpdateGQLModel,
        user_roles: typing.List[dict],
        rbacobject_id: IDType,
        db_row: typing.Any
    ) -> typing.Optional[DeleteError[ExamGQLModel]]:
        service = info.ServiceCtx.Services.ExamService
        result = await service.ExecuteServiceMethod(
            service.DeleteEntity(ctx=info.ServiceCtx, entity=exam),
            Error=service.CreateErrorCallback(ErrorClass=DeleteError[ExamGQLModel], code='00000000-0000-4000-8000-000000000003', location='exam_delete', _input=exam),
            OK=lambda result: None,
        )
        return result

