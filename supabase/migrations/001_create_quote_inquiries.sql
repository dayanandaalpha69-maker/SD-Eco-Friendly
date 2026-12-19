create table if not exists public.quote_inquiries (
  id uuid primary key default gen_random_uuid(),
  inquiry_id text not null unique,
  company text not null,
  buyer_type text not null,
  monthly_volume text not null,
  phone text not null,
  email text,
  skus jsonb not null default '[]'::jsonb,
  estimated_total numeric(12,2),
  calculator jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

alter table public.quote_inquiries enable row level security;

drop policy if exists "Public can submit quote inquiries"
  on public.quote_inquiries;

create policy "Public can submit quote inquiries"
  on public.quote_inquiries
  for insert
  to anon, authenticated
  with check (true);
