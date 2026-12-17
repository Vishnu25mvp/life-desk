# Data contract. Every synced table also has: id, version, created_at, updated_at, deleted_at
| Table | Columns |
|---|---|
| notebooks | name, description, colour, sort_order |
| notes | notebook_id?, title, content (JSON), content_text, pinned, favourite, archived |
| tags | name (unique per owner), colour |
| note_tags | note_id, tag_id |
| sticky_notes | title, content, colour, archived |
| task_lists | name, sort_order |
| tasks | list_id?, parent_id?, title, description, priority(low,normal,high,urgent), status(pending,in_progress,completed,cancelled), due_date?, due_time?, estimate_min?, recurrence?, series_id?, occurrence_key?, completed_at?, sort_order, archived |
| reminders | title, description, entity_type?, entity_id?, scheduled_at, timezone, recurrence?, snoozed_until?, status(scheduled,done,dismissed) |
| inbox_items | content, status(new,converted,archived), converted_type?, converted_id? |
| user_settings | key, value |

Local only (never synced): local_settings, connection_profiles, sync_outbox, sync_state, sync_conflicts, local_window_state, notification_history, backup_history.
Server only: users, user_sessions, devices, server_settings, sync_changes, processed_operations, account_audit_events.
