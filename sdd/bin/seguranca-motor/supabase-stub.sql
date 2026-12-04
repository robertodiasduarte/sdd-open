-- supabase-stub.sql — o mínimo do Supabase para montar o banco do projeto num Postgres puro (seguranca-motor, camada 2).
--
-- Roda UMA vez, como o superusuário do Postgres temporário, antes de qualquer migration do projeto. Depois dele, as
-- migrations rodam só como o papel `migrador`, que NÃO é superusuário: `COPY … TO/FROM PROGRAM`, linguagem não
-- confiável (plpython3u), extensão não confiável e leitura de arquivo do servidor falham por falta de privilégio, em vez
-- de executar comando no computador de quem roda o motor.
--
-- Pior caso de propósito: toda tabela nova em public nasce com GRANT ALL para anon e authenticated (o padrão antigo do
-- Supabase). Quem quer o achado `grant_escrita_anon` fora do relatório revoga a escrita na própria migration.
--
-- Este arquivo vem do pacote do SDD Open; o projeto auditado nunca o altera (o motor lê a cópia dele mesmo).

-- Vai inteiro numa só mensagem de consulta (uma transação): qualquer erro desfaz tudo e a camada 2 fica nao_testada.
set client_min_messages = warning;

-- ── papéis da Data API ────────────────────────────────────────────────────────────────────────────────────────────
create role anon nologin noinherit;
create role authenticated nologin noinherit;
create role service_role nologin noinherit bypassrls;

-- papéis que um dump do Supabase costuma citar (grant, owner): existem só para o grant não falhar; nenhum entra
do $$
declare
  papel text;
begin
  foreach papel in array array['postgres', 'supabase_admin', 'authenticator', 'supabase_auth_admin',
                               'supabase_storage_admin', 'dashboard_user', 'supabase_realtime_admin',
                               'supabase_replication_admin', 'supabase_functions_admin', 'supabase_read_only_user',
                               'pgbouncer']
  loop
    if not exists (select 1 from pg_catalog.pg_roles where rolname = papel) then
      execute pg_catalog.format('create role %I nologin', papel);
    end if;
  end loop;
end $$;

grant anon, authenticated, service_role to authenticator;

-- ── quem aplica as migrations do projeto ──────────────────────────────────────────────────────────────────────────
-- LOGIN, sem superusuário, sem criar papel nem banco, sem ignorar RLS; fora de pg_execute_server_program,
-- pg_read_server_files e pg_write_server_files (nenhum grant desses papéis aparece neste arquivo).
create role migrador login nosuperuser nocreaterole nocreatedb noreplication nobypassrls;
grant anon, authenticated, service_role to migrador with admin option;
grant postgres to migrador;
grant create on database postgres to migrador;
alter schema public owner to migrador;
grant usage on schema public to anon, authenticated, service_role, postgres;
grant create on schema public to postgres;

-- ── esquemas do Supabase ──────────────────────────────────────────────────────────────────────────────────────────
create schema auth;
create schema storage;
create schema extensions;
grant usage on schema auth to anon, authenticated, service_role, migrador, postgres;
grant usage on schema storage to anon, authenticated, service_role, migrador, postgres;
grant usage, create on schema extensions to anon, authenticated, service_role, migrador, postgres;

create table auth.users (
  id uuid primary key,
  aud text,
  role text,
  email text unique,
  phone text,
  encrypted_password text,
  email_confirmed_at timestamptz,
  last_sign_in_at timestamptz,
  raw_app_meta_data jsonb default '{}'::jsonb,
  raw_user_meta_data jsonb default '{}'::jsonb,
  is_anonymous boolean not null default false,
  created_at timestamptz default pg_catalog.now(),
  updated_at timestamptz default pg_catalog.now()
);
grant select, references, trigger on auth.users to migrador, postgres;

create function auth.uid() returns uuid
  language sql stable set search_path = pg_catalog
  as $$ select nullif(current_setting('request.jwt.claim.sub', true), '')::uuid $$;
create function auth.role() returns text
  language sql stable set search_path = pg_catalog
  as $$ select nullif(current_setting('request.jwt.claim.role', true), '')::text $$;
create function auth.jwt() returns jsonb
  language sql stable set search_path = pg_catalog
  as $$ select coalesce(nullif(current_setting('request.jwt.claims', true), ''), '{}')::jsonb $$;
create function auth.email() returns text
  language sql stable set search_path = pg_catalog
  as $$ select nullif(current_setting('request.jwt.claim.email', true), '')::text $$;
grant execute on function auth.uid(), auth.role(), auth.jwt(), auth.email() to public;

create table storage.buckets (
  id text primary key,
  name text not null unique,
  owner uuid,
  public boolean default false,
  file_size_limit bigint,
  allowed_mime_types text[],
  created_at timestamptz default pg_catalog.now(),
  updated_at timestamptz default pg_catalog.now()
);
create table storage.objects (
  id uuid primary key,
  bucket_id text references storage.buckets (id),
  name text,
  owner uuid,
  metadata jsonb,
  created_at timestamptz default pg_catalog.now(),
  updated_at timestamptz default pg_catalog.now()
);
alter table storage.objects enable row level security;
alter table storage.buckets enable row level security;
-- políticas em storage.objects são comuns nas migrations: o migrador é o dono das duas tabelas
alter table storage.buckets owner to migrador;
alter table storage.objects owner to migrador;

create function storage.foldername(name text) returns text[]
  language sql immutable set search_path = pg_catalog
  as $$ select (pg_catalog.string_to_array(name, '/'))[1:pg_catalog.array_length(pg_catalog.string_to_array(name, '/'), 1) - 1] $$;
create function storage.filename(name text) returns text
  language sql immutable set search_path = pg_catalog
  as $$ select (pg_catalog.string_to_array(name, '/'))[pg_catalog.array_length(pg_catalog.string_to_array(name, '/'), 1)] $$;
grant execute on function storage.foldername(text), storage.filename(text) to public;

-- ── pior caso: tabela, sequência e função novas em public nascem abertas à Data API ──────────────────────────────
alter default privileges for role migrador in schema public grant all on tables to anon, authenticated, service_role;
alter default privileges for role migrador in schema public grant all on sequences to anon, authenticated, service_role;
alter default privileges for role migrador in schema public grant all on functions to anon, authenticated, service_role;
alter default privileges for role postgres in schema public grant all on tables to anon, authenticated, service_role;
alter default privileges for role postgres in schema public grant all on sequences to anon, authenticated, service_role;
alter default privileges for role postgres in schema public grant all on functions to anon, authenticated, service_role;
