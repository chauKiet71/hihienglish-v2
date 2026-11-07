// Keep the legacy months column nullable while older application instances can
// still read it. New plans use duration_value and duration_unit.
export const expandProDurationSchema = `
ALTER TABLE public.pro_plans ALTER COLUMN months DROP NOT NULL;
DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_constraint
    WHERE conrelid = 'public.pro_plans'::regclass
      AND conname = 'pro_plans_duration_check'
  ) THEN
    ALTER TABLE public.pro_plans ADD CONSTRAINT pro_plans_duration_check CHECK (
      (duration_value IS NULL AND duration_unit IS NULL) OR
      (duration_value IS NOT NULL AND duration_unit IS NOT NULL AND
       ((duration_unit = 'day' AND duration_value BETWEEN 1 AND 3650) OR
        (duration_unit = 'month' AND duration_value BETWEEN 1 AND 120) OR
        (duration_unit = 'year' AND duration_value BETWEEN 1 AND 10)))
    );
  END IF;
END $$;
`;
