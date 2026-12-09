create table public.enquiries (
 id uuid primary key,
 created_at timestamptz not null default now(),
 name text not null check(char_length(name) between 1 and 160),
 phone text not null check(phone ~ '^[0-9]{10,15}$'),
 company text not null default '' check(char_length(company)<=160),
 message text not null check(char_length(message) between 1 and 2500),
 service text not null check(char_length(service)<=100),
 page text not null check(char_length(page)<=100),
 details jsonb not null default '{}' check(octet_length(details::text)<=8000),
 attribution jsonb not null default '{}' check(octet_length(attribution::text)<=4000),
 status text not null default 'new' check(status in ('new','contacted','qualified','closed')),
 privacy_version text not null default '2026-12-09'
);
alter table public.enquiries enable row level security;
revoke all on public.enquiries from anon,authenticated;
grant all on public.enquiries to service_role;
create index enquiries_created_at_idx on public.enquiries(created_at desc);
create table public.enquiry_rate_limits (
 bucket text primary key,
 window_start timestamptz not null,
 requests integer not null
);
alter table public.enquiry_rate_limits enable row level security;
revoke all on public.enquiry_rate_limits from anon,authenticated;
grant all on public.enquiry_rate_limits to service_role;
create function public.consume_enquiry_limit(p_bucket text) returns boolean
language plpgsql security invoker set search_path = '' as $$
declare n integer;
begin
 delete from public.enquiry_rate_limits where window_start < now()-interval '1 day';
 insert into public.enquiry_rate_limits(bucket,window_start,requests)
 values(p_bucket,now(),1)
 on conflict(bucket) do update set
 requests=case when enquiry_rate_limits.window_start < now()-interval '10 minutes' then 1 else enquiry_rate_limits.requests+1 end,
 window_start=case when enquiry_rate_limits.window_start < now()-interval '10 minutes' then now() else enquiry_rate_limits.window_start end
 returning requests into n;
 return n<=5;
end $$;
revoke all on function public.consume_enquiry_limit(text) from public,anon,authenticated;
grant execute on function public.consume_enquiry_limit(text) to service_role;
