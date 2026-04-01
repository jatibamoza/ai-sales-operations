"""Pydantic models for Salesforce objects."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class Lead(BaseModel):
    Id: str
    FirstName: Optional[str] = None
    LastName: str
    Company: str
    Email: str
    Phone: Optional[str] = None
    LeadSource: str
    Status: str
    CreatedDate: datetime
    Description: str
    NumberOfEmployees: Optional[int] = None
    Industry: Optional[str] = None
    Rating: Optional[str] = None
    Custom_Notes__c: str = ""
    OwnerId: Optional[str] = None
    Recommended_Listings__c: Optional[str] = None


class LeadUpdate(BaseModel):
    FirstName: Optional[str] = None
    LastName: Optional[str] = None
    Company: Optional[str] = None
    Email: Optional[str] = None
    Phone: Optional[str] = None
    LeadSource: Optional[str] = None
    Status: Optional[str] = None
    Description: Optional[str] = None
    NumberOfEmployees: Optional[int] = None
    Industry: Optional[str] = None
    Rating: Optional[str] = None
    Custom_Notes__c: Optional[str] = None
    OwnerId: Optional[str] = None
    Recommended_Listings__c: Optional[str] = None


class Account(BaseModel):
    Id: str
    Name: str
    Type: str
    Industry: str
    BillingCity: str
    Phone: str
    Description: str
    OwnerId: str
    Owner_Name__c: str


class Opportunity(BaseModel):
    Id: str
    Name: str
    AccountId: str
    StageName: str
    CloseDate: str
    Amount: Optional[float] = None
    Description: str
    OwnerId: str
    Owner_Name__c: str
    Loss_Reason__c: Optional[str] = None


class OpportunityUpdate(BaseModel):
    Name: Optional[str] = None
    StageName: Optional[str] = None
    CloseDate: Optional[str] = None
    Amount: Optional[float] = None
    Description: Optional[str] = None
    OwnerId: Optional[str] = None
    Owner_Name__c: Optional[str] = None
    Loss_Reason__c: Optional[str] = None


class User(BaseModel):
    Id: str
    Name: str
    Role: str
    IsActive: bool
    Speciality__c: Optional[str] = None


class Task(BaseModel):
    Id: str
    Subject: str
    Description: str
    WhoId: str
    OwnerId: str
    Priority: str
    Status: str = "Not Started"
    ActivityDate: str


class TaskCreate(BaseModel):
    Subject: str
    Description: str
    WhoId: str
    OwnerId: str
    Priority: str = "Normal"
    Status: str = "Not Started"
    ActivityDate: str


class Listing(BaseModel):
    id: str
    building: str
    operator: str
    area: str
    postcode: str
    capacity: str
    price_per_desk: float
    available_from: str
    amenities: list[str]
    notes: str
