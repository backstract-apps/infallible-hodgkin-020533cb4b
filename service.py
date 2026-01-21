from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_user_id(db: Session, id: int):

    query = db.query(models.User)
    query = query.filter(and_(models.User.id == id))

    user_one = query.first()

    user_one = (
        (user_one.to_dict() if hasattr(user_one, "to_dict") else vars(user_one))
        if user_one
        else user_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_one": user_one},
    }
    return res


async def put_user_id(db: Session, raw_data: schemas.PutUserId):
    id: int = raw_data.id
    name: str = raw_data.name
    age: int = raw_data.age
    address: str = raw_data.address
    phone: int = raw_data.phone

    query = db.query(models.User)
    query = query.filter(and_(models.User.id == id))
    user_edited_record = query.first()

    if user_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "name": name,
            "phone": phone,
            "address": address,
        }.items():
            setattr(user_edited_record, key, value)

        db.commit()

        db.refresh(user_edited_record)

        user_edited_record = (
            user_edited_record.to_dict()
            if hasattr(user_edited_record, "to_dict")
            else vars(user_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_edited_record": user_edited_record},
    }
    return res


async def get_user(db: Session):

    query = db.query(models.User)

    user_all = query.all()
    user_all = [new_data.to_dict() for new_data in user_all] if user_all else user_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_all": user_all},
    }
    return res


async def delete_user_id(db: Session, id: int):

    query = db.query(models.User)
    query = query.filter(and_(models.User.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_deleted = record_to_delete.to_dict()
    else:
        user_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_deleted": user_deleted},
    }
    return res


async def post_user(db: Session, raw_data: schemas.PostUser):
    name: str = raw_data.name
    age: int = raw_data.age
    address: str = raw_data.address
    phone: int = raw_data.phone

    record_to_be_added = {"age": age, "name": name, "phone": phone, "address": address}
    new_user = models.User(**record_to_be_added)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    user_inserted_record = new_user.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"data": user_inserted_record},
    }
    return res


async def post_students_create(db: Session, raw_data: schemas.PostStudentsCreate):
    name: str = raw_data.name
    email: str = raw_data.email

    record_to_be_added = {"name": name, "email": email}
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_data = new_students.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"data": students_data},
    }
    return res
