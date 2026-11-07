// Existing plans retain their exact duration in calendar months.
export const backfillProDurations = `
UPDATE public.pro_plans
SET duration_value = COALESCE(duration_value, months),
    duration_unit = COALESCE(duration_unit, 'month')
WHERE months IS NOT NULL AND (duration_value IS NULL OR duration_unit IS NULL);
`;
