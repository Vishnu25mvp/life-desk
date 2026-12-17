# Sync protocol (read for M04-T04 and M05)
Outbox: op_id, entity_type, entity_id, op(create,update,delete), payload, base_version, device_id, created_at, retry_count, next_retry_at, status(pending,sent,conflict,rejected), last_error.

POST /api/v1/sync/push  {deviceId, operations:[...]} (max 100)
 -> {results:[{opId, status: accepted|rejected|conflict, version?, serverEntity?, error?}]}
GET /api/v1/sync/pull?cursor=N&limit=100
 -> {changes:[{seq, entityType, entityId, op, version, data}], nextCursor, hasMore}
 -> 410 when the cursor is older than retention: client uses GET /sync/snapshot.

Rules
1. Server applies each operation, its sync_changes row and processed_operations row in one transaction.
2. A repeated op_id returns the first result.
3. base_version different from server version = conflict.
4. Change order must be commit-safe per user (lock a per-user counter row when assigning seq).
5. Client applies changes and saves the cursor in one transaction.
6. A pulled change never overwrites a row with pending outbox entries; record a conflict.
7. After an accepted push, update the base_version of later queued operations for that entity.
8. Backoff: 2s doubling to 5 min, with jitter. Stop on 401 until login.
