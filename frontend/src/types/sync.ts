export interface FieldChange {
  old_value: unknown;
  new_value: unknown;
}

export interface SyncHistoryEntry {
  id: string;
  timestamp: string;
  operation: string;
  object_type: string;
  record_id: string;
  lead_id: string;
  fields_changed: Record<string, FieldChange>;
}
