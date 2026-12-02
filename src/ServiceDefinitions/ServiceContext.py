import dataclasses
import typing

from src.Dataloaders import LoaderMap

if typing.TYPE_CHECKING:
    from src.ServiceDefinitions.Domain_Granting.Admission import (
        AdmissionService as _AdmissionService,
        PaymentInfoService as _PaymentInfoService,
        PaymentService as _PaymentService,
    )
    from src.ServiceDefinitions.Domain_Granting.Plan import (
        ClassificationPlanService as _ClassificationPlanService,
        PlanItemService as _PlanItemService,
        EvaluationService as _EvaluationService,
        ExamService as _ExamService,
        PlanService as _PlanService,
    )
    from src.ServiceDefinitions.Domain_Granting.Program import (
        ClassificationLevelService as _ClassificationLevelService,
        ClassificationService as _ClassificationService,
        ClassificationTypeService as _ClassificationTypeService,
        LessonService as _LessonService,
        LessonTypeService as _LessonTypeService,
        ProgramFormTypeService as _ProgramFormTypeService,
        ProgramLanguageTypeService as _ProgramLanguageTypeService,
        ProgramLevelTypeService as _ProgramLevelTypeService,
        ProgramService as _ProgramService,
        ProgramTitleTypeService as _ProgramTitleTypeService,
        ProgramTypeService as _ProgramTypeService,
        SemesterService as _SemesterService,
        SubjectService as _SubjectService,
        TopicService as _TopicService,
    )
    from src.ServiceDefinitions.Domain_Granting.Student import (
        ProgramStudentDocumentService as _ProgramStudentDocumentService,
        ProgramStudentMessageService as _ProgramStudentMessageService,
        ProgramStudentService as _ProgramStudentService,
    )


@dataclasses.dataclass(frozen=True)
class ServiceRegistry:
    @property
    def AdmissionService(self) -> type['_AdmissionService']:
        from src.ServiceDefinitions.Domain_Granting.Admission import AdmissionService
        return AdmissionService

    @property
    def PaymentService(self) -> type['_PaymentService']:
        from src.ServiceDefinitions.Domain_Granting.Admission import PaymentService
        return PaymentService

    @property
    def PaymentInfoService(self) -> type['_PaymentInfoService']:
        from src.ServiceDefinitions.Domain_Granting.Admission import PaymentInfoService
        return PaymentInfoService

    @property
    def EvaluationService(self) -> type['_EvaluationService']:
        from src.ServiceDefinitions.Domain_Granting.Plan import EvaluationService
        return EvaluationService

    @property
    def ExamService(self) -> type['_ExamService']:
        from src.ServiceDefinitions.Domain_Granting.Plan import ExamService
        return ExamService

    @property
    def PlanService(self) -> type['_PlanService']:
        from src.ServiceDefinitions.Domain_Granting.Plan import PlanService
        return PlanService

    @property
    def PlanItemService(self) -> type['_PlanItemService']:
        from src.ServiceDefinitions.Domain_Granting.Plan import PlanItemService
        return PlanItemService

    @property
    def ClassificationPlanService(self) -> type['_ClassificationPlanService']:
        from src.ServiceDefinitions.Domain_Granting.Plan import ClassificationPlanService
        return ClassificationPlanService

    @property
    def ProgramService(self) -> type['_ProgramService']:
        from src.ServiceDefinitions.Domain_Granting.Program import ProgramService
        return ProgramService

    @property
    def ProgramTypeService(self) -> type['_ProgramTypeService']:
        from src.ServiceDefinitions.Domain_Granting.Program import ProgramTypeService
        return ProgramTypeService

    @property
    def ProgramFormTypeService(self) -> type['_ProgramFormTypeService']:
        from src.ServiceDefinitions.Domain_Granting.Program import ProgramFormTypeService
        return ProgramFormTypeService

    @property
    def ProgramLanguageTypeService(self) -> type['_ProgramLanguageTypeService']:
        from src.ServiceDefinitions.Domain_Granting.Program import ProgramLanguageTypeService
        return ProgramLanguageTypeService

    @property
    def ProgramLevelTypeService(self) -> type['_ProgramLevelTypeService']:
        from src.ServiceDefinitions.Domain_Granting.Program import ProgramLevelTypeService
        return ProgramLevelTypeService

    @property
    def ProgramTitleTypeService(self) -> type['_ProgramTitleTypeService']:
        from src.ServiceDefinitions.Domain_Granting.Program import ProgramTitleTypeService
        return ProgramTitleTypeService

    @property
    def ClassificationService(self) -> type['_ClassificationService']:
        from src.ServiceDefinitions.Domain_Granting.Program import ClassificationService
        return ClassificationService

    @property
    def ClassificationLevelService(self) -> type['_ClassificationLevelService']:
        from src.ServiceDefinitions.Domain_Granting.Program import ClassificationLevelService
        return ClassificationLevelService

    @property
    def ClassificationTypeService(self) -> type['_ClassificationTypeService']:
        from src.ServiceDefinitions.Domain_Granting.Program import ClassificationTypeService
        return ClassificationTypeService

    @property
    def LessonService(self) -> type['_LessonService']:
        from src.ServiceDefinitions.Domain_Granting.Program import LessonService
        return LessonService

    @property
    def LessonTypeService(self) -> type['_LessonTypeService']:
        from src.ServiceDefinitions.Domain_Granting.Program import LessonTypeService
        return LessonTypeService

    @property
    def SemesterService(self) -> type['_SemesterService']:
        from src.ServiceDefinitions.Domain_Granting.Program import SemesterService
        return SemesterService

    @property
    def SubjectService(self) -> type['_SubjectService']:
        from src.ServiceDefinitions.Domain_Granting.Program import SubjectService
        return SubjectService

    @property
    def TopicService(self) -> type['_TopicService']:
        from src.ServiceDefinitions.Domain_Granting.Program import TopicService
        return TopicService

    @property
    def ProgramStudentService(self) -> type['_ProgramStudentService']:
        from src.ServiceDefinitions.Domain_Granting.Student import ProgramStudentService
        return ProgramStudentService

    @property
    def ProgramStudentDocumentService(self) -> type['_ProgramStudentDocumentService']:
        from src.ServiceDefinitions.Domain_Granting.Student import ProgramStudentDocumentService
        return ProgramStudentDocumentService

    @property
    def ProgramStudentMessageService(self) -> type['_ProgramStudentMessageService']:
        from src.ServiceDefinitions.Domain_Granting.Student import ProgramStudentMessageService
        return ProgramStudentMessageService


SERVICES = ServiceRegistry()


@dataclasses.dataclass
class ServiceContext:
    loaders: LoaderMap
    user: typing.Any = None
    ug_client: typing.Callable[..., typing.Awaitable[typing.Any]] = None
    request: typing.Any = None
    session: typing.Any = None

    Services: ServiceRegistry = SERVICES

    # uoishelpers helpers commonly expect info.context to behave like a dict
    # with at least the key "loaders". Keeping these methods lets us pass a
    # typed ServiceContext directly as Strawberry context.
    @property
    def context(self) -> "ServiceContext":
        """``uoishelpers`` input models call ``info.context``; expose self."""
        return self

    def __getitem__(self, key: str) -> typing.Any:
        return getattr(self, key)

    def get(self, key: str, default: typing.Any = None) -> typing.Any:
        return getattr(self, key, default)

    def __contains__(self, key: str) -> bool:
        return hasattr(self, key)
