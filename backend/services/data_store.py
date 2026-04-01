"""In-memory data store loaded from JSON files. Mimics Salesforce data access."""

import json
import os
from datetime import datetime

from config import DATA_DIR
from models import (
    Account,
    Lead,
    Listing,
    Opportunity,
    ProcessingResult,
    Task,
    User,
)
from models.sync import FieldChange, SyncHistoryEntry


class DataStore:
    """Singleton in-memory store for all Salesforce objects and listings."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self._leads: dict[str, Lead] = {}
        self._accounts: dict[str, Account] = {}
        self._opportunities: dict[str, Opportunity] = {}
        self._users: dict[str, User] = {}
        self._tasks: dict[str, Task] = {}
        self._listings: dict[str, Listing] = {}
        self._sync_history: list[SyncHistoryEntry] = []
        self._processing_results: dict[str, ProcessingResult] = {}
        self._task_counter: int = 0
        self._sync_counter: int = 0
        self._load_data()

    def _load_data(self):
        """Load Salesforce data and listings from JSON files."""
        sf_path = os.path.join(DATA_DIR, "Test Data.json")
        listings_path = os.path.join(DATA_DIR, "Test Listings.json")

        with open(sf_path, encoding="utf-8") as f:
            sf_data = json.load(f)

        for lead in sf_data["leads"]:
            obj = Lead(**lead)
            self._leads[obj.Id] = obj

        for account in sf_data["accounts"]:
            obj = Account(**account)
            self._accounts[obj.Id] = obj

        for opp in sf_data["opportunities"]:
            obj = Opportunity(**opp)
            self._opportunities[obj.Id] = obj

        for user in sf_data["users"]:
            obj = User(**user)
            self._users[obj.Id] = obj

        with open(listings_path, encoding="utf-8") as f:
            listings_data = json.load(f)

        for listing in listings_data:
            obj = Listing(**listing)
            self._listings[obj.id] = obj

    # --- Lead operations ---

    def get_leads(self) -> list[Lead]:
        return list(self._leads.values())

    def get_lead(self, lead_id: str) -> Lead | None:
        return self._leads.get(lead_id)

    def update_lead(self, lead_id: str, fields: dict, log_sync: bool = True, sync_lead_id: str | None = None) -> bool:
        lead = self._leads.get(lead_id)
        if not lead:
            return False

        old_values = {}
        for key, value in fields.items():
            if hasattr(lead, key):
                old_values[key] = getattr(lead, key)
                setattr(lead, key, value)

        if log_sync and old_values:
            self._log_sync(
                operation="UPDATE",
                object_type="Lead",
                record_id=lead_id,
                lead_id=sync_lead_id or lead_id,
                fields=fields,
                old_values=old_values,
            )
        return True

    # --- Account operations ---

    def get_accounts(self) -> list[Account]:
        return list(self._accounts.values())

    def get_account(self, account_id: str) -> Account | None:
        return self._accounts.get(account_id)

    # --- Opportunity operations ---

    def get_opportunities(self) -> list[Opportunity]:
        return list(self._opportunities.values())

    def get_opportunity(self, opp_id: str) -> Opportunity | None:
        return self._opportunities.get(opp_id)

    def update_opportunity(self, opp_id: str, fields: dict, log_sync: bool = True, sync_lead_id: str | None = None) -> bool:
        opp = self._opportunities.get(opp_id)
        if not opp:
            return False

        old_values = {}
        for key, value in fields.items():
            if hasattr(opp, key):
                old_values[key] = getattr(opp, key)
                setattr(opp, key, value)

        if log_sync and old_values:
            self._log_sync(
                operation="UPDATE",
                object_type="Opportunity",
                record_id=opp_id,
                lead_id=sync_lead_id or "",
                fields=fields,
                old_values=old_values,
            )
        return True

    # --- User operations ---

    def get_users(self) -> list[User]:
        return list(self._users.values())

    def get_user(self, user_id: str) -> User | None:
        return self._users.get(user_id)

    # --- Task operations ---

    def get_tasks(self) -> list[Task]:
        return list(self._tasks.values())

    def get_task(self, task_id: str) -> Task | None:
        return self._tasks.get(task_id)

    def create_task(self, subject: str, description: str, who_id: str, owner_id: str,
                    priority: str = "Normal", status: str = "Not Started",
                    activity_date: str = "", log_sync: bool = True) -> Task:
        self._task_counter += 1
        task_id = f"00T5g00000T{self._task_counter:03d}"
        task = Task(
            Id=task_id,
            Subject=subject,
            Description=description,
            WhoId=who_id,
            OwnerId=owner_id,
            Priority=priority,
            Status=status,
            ActivityDate=activity_date,
        )
        self._tasks[task_id] = task

        if log_sync:
            self._log_sync(
                operation="CREATE",
                object_type="Task",
                record_id=task_id,
                lead_id=who_id,
                fields=task.model_dump(),
                old_values={},
            )
        return task

    # --- Listing operations ---

    def get_listings(self) -> list[Listing]:
        return list(self._listings.values())

    def get_listing(self, listing_id: str) -> Listing | None:
        return self._listings.get(listing_id)

    # --- Processing results ---

    def get_processing_result(self, lead_id: str) -> ProcessingResult | None:
        return self._processing_results.get(lead_id)

    def get_all_processing_results(self) -> dict[str, ProcessingResult]:
        return dict(self._processing_results)

    def set_processing_result(self, lead_id: str, result: ProcessingResult):
        self._processing_results[lead_id] = result

    # --- Sync history ---

    def _log_sync(self, operation: str, object_type: str, record_id: str,
                  lead_id: str, fields: dict, old_values: dict):
        self._sync_counter += 1
        entry = SyncHistoryEntry(
            id=f"SH{self._sync_counter:04d}",
            timestamp=datetime.utcnow(),
            operation=operation,
            object_type=object_type,
            record_id=record_id,
            lead_id=lead_id,
            fields_changed={
                k: FieldChange(old_value=old_values.get(k), new_value=v)
                for k, v in fields.items()
            },
        )
        self._sync_history.append(entry)

    def get_sync_history(self) -> list[SyncHistoryEntry]:
        return list(self._sync_history)

    def get_sync_history_for_lead(self, lead_id: str) -> list[SyncHistoryEntry]:
        return [e for e in self._sync_history if e.lead_id == lead_id]

    # --- SOQL-style query ---

    def query(self, soql: str) -> list[dict]:
        """Basic SOQL query support: SELECT fields FROM Object [WHERE field = 'value']."""
        soql = soql.strip()

        # Parse SELECT ... FROM ... [WHERE ...]
        upper = soql.upper()
        select_idx = upper.index("SELECT") + 6
        from_idx = upper.index("FROM")
        fields_str = soql[select_idx:from_idx].strip()

        where_idx = upper.find("WHERE")
        if where_idx > -1:
            object_name = soql[from_idx + 4:where_idx].strip()
            where_clause = soql[where_idx + 5:].strip()
        else:
            object_name = soql[from_idx + 4:].strip()
            where_clause = None

        # Get the collection
        collections = {
            "Lead": self.get_leads,
            "Account": self.get_accounts,
            "Opportunity": self.get_opportunities,
            "User": self.get_users,
            "Task": self.get_tasks,
        }

        getter = collections.get(object_name)
        if not getter:
            return []

        records = [r.model_dump() for r in getter()]

        # Apply WHERE filter
        if where_clause:
            records = self._apply_where(records, where_clause)

        # Select fields
        if fields_str.strip() != "*":
            field_names = [f.strip() for f in fields_str.split(",")]
            records = [{k: r.get(k) for k in field_names if k in r} for r in records]

        return records

    def _apply_where(self, records: list[dict], where_clause: str) -> list[dict]:
        """Apply a simple WHERE clause: field = 'value' or field = value."""
        # Support: field = 'value'
        parts = where_clause.split("=", 1)
        if len(parts) != 2:
            return records

        field = parts[0].strip()
        value = parts[1].strip().strip("'\"")

        result = []
        for record in records:
            record_val = record.get(field)
            if record_val is not None and str(record_val) == value:
                result.append(record)
        return result


# Module-level singleton
data_store = DataStore()
