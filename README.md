## race conditions

Customer A reads spot 101: AVAILABLE.
Customer B reads spot 101: AVAILABLE.
Customer A updates it to RESERVED.
Customer B also updates it to RESERVED.

Both customers might receive a successful reservation confirmation.

This is a race condition.

##  Database row-level locking with [select .... For Update;]
```code
Customer A starts a transaction:
BEGIN;

SELECT spot_id, status
FROM parking_spots
WHERE spot_id = 101
FOR UPDATE;


```
For Update clause locks the selected row.
Other transactions attempting to acquire a conflicting lock on spot 101 must wait until Customer A's transaction finishes. 

If Customer A still holds the lock, Customer B waits.
After Customer A commits, Customer B acquires the lock and sees the updated status:

RESERVED

Customer B must now reject the reservation attempt because the spot is no longer available.

Result: Only Customer A successfully reserves spot 101.
## Atomic conditional update 

UPDATE parking_spots
SET
    status = 'RESERVED',
    reservation_id = 'RES001',
    reservation_expires_at = NOW() + INTERVAL '5 minutes'
WHERE spot_id = 101
  AND status = 'AVAILABLE'
RETURNING spot_id;
## Distributed locks
