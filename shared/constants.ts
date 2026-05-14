// Shared constants used by both mobile and backend (via docs/copy)

export const RETURN_STATUSES = [
  'pending',
  'driver_assigned',
  'picked_up',
  'at_store',
  'completed',
  'failed',
] as const;

export const BASE_RETURN_FEE = 9.99; // CAD
export const DRIVER_PAYOUT_PERCENT = 0.75; // 75% of fee goes to driver
