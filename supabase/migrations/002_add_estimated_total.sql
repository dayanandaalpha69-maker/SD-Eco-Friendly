alter table public.quote_inquiries
  add column if not exists estimated_total numeric(12,2);
