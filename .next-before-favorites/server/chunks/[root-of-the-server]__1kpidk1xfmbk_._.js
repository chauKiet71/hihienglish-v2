module.exports=[23862,t=>t.a(async(e,a)=>{try{var i=await t.y("pg-587764f78a6c7a9c");t.n(i),a()}catch(t){a(t)}},!0),68439,t=>t.a(async(e,a)=>{try{var i=t.i(23862),s=t.i(35485),E=t.i(42744),N=e([i]);if([i]=N.then?(await N)():N,!process.env.DATABASE_URL)throw Error("DATABASE_URL is required for the server");let _=new i.default.Pool({connectionString:process.env.DATABASE_URL,max:5,idleTimeoutMillis:3e4});_.on("error",t=>console.error("Database pool error:",t));let L=`
CREATE TABLE IF NOT EXISTS admin_users (
  id uuid PRIMARY KEY, email text NOT NULL UNIQUE, password_hash text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS admin_sessions (
  token_hash text PRIMARY KEY, admin_id uuid NOT NULL REFERENCES admin_users(id) ON DELETE CASCADE,
  expires_at timestamptz NOT NULL
);
CREATE TABLE IF NOT EXISTS app_users (
  id uuid PRIMARY KEY, email text NOT NULL UNIQUE, display_name text NOT NULL,
  password_hash text, google_sub text, email_verified_at timestamptz,
  study_state jsonb, avatar_url text, avatar_public_id text,
  disabled_at timestamptz, created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS app_sessions (
  token_hash text PRIMARY KEY, user_id uuid NOT NULL REFERENCES app_users(id) ON DELETE CASCADE,
  expires_at timestamptz NOT NULL
);
CREATE TABLE IF NOT EXISTS app_email_codes (
  user_id uuid NOT NULL REFERENCES app_users(id) ON DELETE CASCADE,
  purpose text NOT NULL CHECK (purpose IN ('verify','reset')),
  code_hash text NOT NULL, expires_at timestamptz NOT NULL,
  attempts integer NOT NULL DEFAULT 0, sent_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY(user_id,purpose)
);
CREATE TABLE IF NOT EXISTS pro_plans (
  id uuid PRIMARY KEY, name text NOT NULL,
  months integer CHECK (months BETWEEN 1 AND 120),
  duration_value integer, duration_unit text,
  CONSTRAINT pro_plans_duration_check CHECK (
    (duration_value IS NULL AND duration_unit IS NULL) OR
    (duration_value IS NOT NULL AND duration_unit IS NOT NULL AND
     ((duration_unit = 'day' AND duration_value BETWEEN 1 AND 3650) OR
      (duration_unit = 'month' AND duration_value BETWEEN 1 AND 120) OR
      (duration_unit = 'year' AND duration_value BETWEEN 1 AND 10)))
  ),
  price_vnd bigint NOT NULL CHECK (price_vnd >= 0), discount_percent integer NOT NULL DEFAULT 0 CHECK (discount_percent BETWEEN 0 AND 100),
  active boolean NOT NULL DEFAULT false, archived_at timestamptz, created_at timestamptz NOT NULL DEFAULT now(), updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS content_access (
  content_id text PRIMARY KEY, access text NOT NULL CHECK (access IN ('free', 'pro')),
  updated_at timestamptz NOT NULL DEFAULT now(), updated_by uuid REFERENCES admin_users(id)
);
CREATE TABLE IF NOT EXISTS payments (
  id uuid PRIMARY KEY, user_id uuid NOT NULL REFERENCES app_users(id), plan_id uuid REFERENCES pro_plans(id),
  amount_vnd bigint NOT NULL CHECK (amount_vnd >= 0), status text NOT NULL CHECK (status IN ('pending','paid','failed','refunded')),
  provider text, provider_reference text UNIQUE, transfer_code text UNIQUE,
  plan_name text, duration_value integer, duration_unit text,
  created_at timestamptz NOT NULL DEFAULT now(), paid_at timestamptz
);
CREATE TABLE IF NOT EXISTS pro_subscriptions (
  id uuid PRIMARY KEY, user_id uuid NOT NULL REFERENCES app_users(id), plan_id uuid REFERENCES pro_plans(id),
  payment_id uuid UNIQUE REFERENCES payments(id), starts_at timestamptz NOT NULL, ends_at timestamptz NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(), CHECK (ends_at > starts_at)
);
CREATE INDEX IF NOT EXISTS payments_created_at_idx ON payments(created_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS payments_transfer_code_idx ON payments(transfer_code) WHERE transfer_code IS NOT NULL;
CREATE INDEX IF NOT EXISTS subscriptions_user_ends_idx ON pro_subscriptions(user_id, ends_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS app_users_google_sub_idx ON app_users(google_sub) WHERE google_sub IS NOT NULL;
CREATE INDEX IF NOT EXISTS app_sessions_expires_idx ON app_sessions(expires_at);
`,u={admin_users:["id uuid","email text NOT NULL","password_hash text NOT NULL","created_at timestamptz NOT NULL DEFAULT now()"],admin_sessions:["token_hash text","admin_id uuid NOT NULL","expires_at timestamptz NOT NULL"],app_users:["id uuid","email text NOT NULL","display_name text NOT NULL","password_hash text","google_sub text","email_verified_at timestamptz","study_state jsonb","avatar_url text","avatar_public_id text","disabled_at timestamptz","created_at timestamptz NOT NULL DEFAULT now()"],app_sessions:["token_hash text","user_id uuid NOT NULL","expires_at timestamptz NOT NULL"],app_email_codes:["user_id uuid NOT NULL","purpose text NOT NULL","code_hash text NOT NULL","expires_at timestamptz NOT NULL","attempts integer NOT NULL DEFAULT 0","sent_at timestamptz NOT NULL DEFAULT now()"],pro_plans:["id uuid","name text NOT NULL","months integer","duration_value integer","duration_unit text","price_vnd bigint NOT NULL","discount_percent integer NOT NULL DEFAULT 0","active boolean NOT NULL DEFAULT false","archived_at timestamptz","created_at timestamptz NOT NULL DEFAULT now()","updated_at timestamptz NOT NULL DEFAULT now()"],content_access:["content_id text","access text NOT NULL","updated_at timestamptz NOT NULL DEFAULT now()","updated_by uuid"],payments:["id uuid","user_id uuid NOT NULL","plan_id uuid","amount_vnd bigint NOT NULL","status text NOT NULL","provider text","provider_reference text","transfer_code text","plan_name text","duration_value integer","duration_unit text","created_at timestamptz NOT NULL DEFAULT now()","paid_at timestamptz"],pro_subscriptions:["id uuid","user_id uuid NOT NULL","plan_id uuid","payment_id uuid","starts_at timestamptz NOT NULL","ends_at timestamptz NOT NULL","created_at timestamptz NOT NULL DEFAULT now()"]},T=`DO $$
BEGIN
  IF to_regclass('public.vip_plans') IS NOT NULL THEN
    IF to_regclass('public.pro_plans') IS NOT NULL THEN
      RAISE EXCEPTION 'Both legacy and Pro plan tables exist';
    END IF;
    ALTER TABLE public.vip_plans RENAME TO pro_plans;
  END IF;
  IF to_regclass('public.vip_subscriptions') IS NOT NULL THEN
    IF to_regclass('public.pro_subscriptions') IS NOT NULL THEN
      RAISE EXCEPTION 'Both legacy and Pro subscription tables exist';
    END IF;
    ALTER TABLE public.vip_subscriptions RENAME TO pro_subscriptions;
  END IF;
END $$;`,o=`DO $$
BEGIN
  IF EXISTS (
    SELECT 1 FROM pg_constraint
    WHERE conrelid = 'public.content_access'::regclass
      AND conname = 'content_access_access_check'
      AND pg_get_constraintdef(oid) ILIKE '%vip%'
  ) OR EXISTS (SELECT 1 FROM public.content_access WHERE access = 'vip') THEN
    ALTER TABLE public.content_access DROP CONSTRAINT IF EXISTS content_access_access_check;
    UPDATE public.content_access SET access = 'pro' WHERE access = 'vip';
    ALTER TABLE public.content_access ADD CONSTRAINT content_access_access_check
      CHECK (access IN ('free', 'pro'));
  END IF;
END $$;`;async function n(t){await t.query(T);let e=L.indexOf("CREATE INDEX IF NOT EXISTS payments_created_at_idx");for(let a of L.slice(0,e).split(";").map(t=>t.trim()).filter(Boolean)){let e=a.match(/^CREATE TABLE IF NOT EXISTS ([a-z_]+)/)?.[1];if(!e||!u[e])throw Error("Unexpected managed table in schema");for(let i of(await t.query(`${a};`),u[e]))await t.query(`ALTER TABLE ${e} ADD COLUMN IF NOT EXISTS ${i}`);"content_access"===e&&await t.query(o)}await t.query(s.f),await t.query(E.f),await t.query("UPDATE pro_plans SET name = regexp_replace(name, 'VIP', 'Pro', 'gi') WHERE name ~* 'VIP'"),await t.query(L.slice(e))}async function r(){let t=await _.connect();try{await t.query("BEGIN"),await t.query("SELECT pg_advisory_xact_lock(754321987)"),await n(t),await t.query("COMMIT"),console.log("Database schema ready")}catch(e){throw await t.query("ROLLBACK"),e}finally{t.release()}}t.s(["migrateDatabase",0,r,"pool",0,_]),a()}catch(t){a(t)}},!1),35485,t=>{"use strict";let e=`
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
`;t.s(["f",0,e])},42744,t=>{"use strict";let e=`
UPDATE public.pro_plans
SET duration_value = COALESCE(duration_value, months),
    duration_unit = COALESCE(duration_unit, 'month')
WHERE months IS NOT NULL AND (duration_value IS NULL OR duration_unit IS NULL);
`;t.s(["f",0,e])}];

//# sourceMappingURL=%5Broot-of-the-server%5D__1kpidk1xfmbk_._.js.map