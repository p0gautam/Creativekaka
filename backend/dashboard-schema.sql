create table public.dashboard_admins (user_id uuid primary key references auth.users(id) on delete cascade);
alter table public.dashboard_admins enable row level security;
revoke all on public.dashboard_admins from anon, authenticated;
grant select on public.dashboard_admins to authenticated;
grant all on public.dashboard_admins to service_role;
create policy admin_self_read on public.dashboard_admins for select to authenticated using (user_id=(select auth.uid()));
grant select on public.enquiries to authenticated;
create policy admin_read_enquiries on public.enquiries for select to authenticated using (exists(select 1 from public.dashboard_admins where user_id=(select auth.uid())));
