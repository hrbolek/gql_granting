from __future__ import annotations

import dataclasses
import datetime
import json
import os
import uuid

import sqlalchemy
from uoishelpers.feeders import ImportModels

from src.DBDefinitions import (
    ClassificationLevelModel,
    ClassificationModel,
    ClassificationPlanModel,
    ClassificationTypeModel,
    LessonModel,
    LessonTypeModel,
    PlanItemModel,
    PlanModel,
    ProgramFormTypeModel,
    ProgramLanguageTypeModel,
    ProgramLevelTypeModel,
    ProgramModel,
    ProgramStudentDocumentModel,
    ProgramStudentMessageModel,
    ProgramStudentModel,
    ProgramTitleTypeModel,
    ProgramTypeModel,
    SemesterModel,
    SubjectModel,
    TopicModel,
)


def get_demodata(filename="./systemdata.json"):
    def datetime_parser(json_dict):
        for (key, value) in json_dict.items():
            if (key in ["date", "startdate", "enddate", "lastchange", "created"]) or ("_at" in key):
                if value is None:
                    dateValueWOtzinfo = None
                else:
                    try:
                        dateValue = datetime.datetime.fromisoformat(value)
                        dateValueWOtzinfo = dateValue.replace(tzinfo=None)
                    except Exception:
                        print("jsonconvert Error", key, value, flush=True)
                        dateValueWOtzinfo = None

                json_dict[key] = dateValueWOtzinfo

            if (key in ["id", "changedby", "createdby", "rbacobject"]) or ("_id" in key):
                if key == "outer_id":
                    json_dict[key] = value
                elif value not in ["", None]:
                    json_dict[key] = uuid.UUID(value)
                else:
                    print(key, value)

        return json_dict

    with open(filename, "r", encoding="utf-8") as f:
        jsonData = json.load(f, object_hook=datetime_parser)

    return jsonData


def _type_models():
    return [
        ProgramFormTypeModel,
        ProgramLanguageTypeModel,
        ProgramLevelTypeModel,
        ProgramTitleTypeModel,
        ProgramTypeModel,
        LessonTypeModel,

        ClassificationLevelModel,
        ClassificationTypeModel,
    ]


def _demo_models():
    return [
        ProgramFormTypeModel,
        ProgramLanguageTypeModel,
        ProgramLevelTypeModel,
        ProgramTitleTypeModel,
        ProgramTypeModel,
        LessonTypeModel,
        ClassificationLevelModel,
        ClassificationTypeModel,
        ClassificationPlanModel,

        ProgramModel,
        SubjectModel,
        SemesterModel,
        TopicModel,
        LessonModel,

        ProgramStudentModel,
        ProgramStudentMessageModel,
        ProgramStudentDocumentModel,

        ClassificationModel,

        PlanModel,
        PlanItemModel,
    ]


async def initDB(asyncSessionMaker, filename="./systemdata.json"):
    """Seed the database with type data and, in DEMODATA mode, demo entities."""
    isDemo = os.environ.get("DEMODATA", None) in ["True", "true"]
    dbModels = _demo_models() if isDemo else _type_models()

    jsonData = get_demodata(filename)
    await ImportModels(asyncSessionMaker, dbModels, jsonData)
    print("data imported", flush=True)


async def init_database_data(asyncSessionMaker) -> None:
    """Idempotent seed hook called from DatabaseRuntime.start()."""
    await initDB(asyncSessionMaker)


async def backupDB(asyncSessionMaker, filename="./systemdata.backup.json"):
    dbModels = _demo_models()
    data = []
    async with asyncSessionMaker() as session:
        for model in dbModels:
            sqlquery = sqlalchemy.select(model)
            rows = await session.execute(sqlquery)
            rowsdict = {}
            for row in rows:
                asdict = dataclasses.asdict(row[0])
                id = asdict.get("id", None)
                if id is None:
                    continue
                rowsdict[id] = asdict
            ids = set(rowsdict.keys())
            todo = set()
            done = set()
            chunk_id = 0
            while len(done) < len(ids):
                for row in rowsdict.values():
                    id = row.get("id", None)
                    if id in done:
                        continue
                    skip_this_id = False
                    for key, value in row.items():
                        if key == "id":
                            continue
                        if value is None:
                            continue
                        if value not in ids:
                            continue
                        if value not in done:
                            skip_this_id = True
                            break
                    if skip_this_id:
                        continue
                    row["_chunk"] = chunk_id
                    todo.add(id)
                print(f"{model.__tablename__} chunk {chunk_id} todo/done/all {len(todo)}/{len(done)}/{len(ids)}")
                if len(todo) == 0:
                    break
                done = done.union(todo)
                todo = set()
                chunk_id += 1
            data.append({
                model.__tablename__: list(rowsdict.values())
            })
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False, default=str)

    print("backup done", flush=True)
