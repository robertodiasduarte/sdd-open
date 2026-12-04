-- catalogo.sql — os achados da camada 2 (seguranca-motor), lidos do CATÁLOGO do banco já montado, nunca do texto das
-- migrations: uma política aberta criada e desfeita por uma migration posterior não existe mais no catálogo.
--
-- Só pg_catalog, pg_policies e information_schema; só o esquema public (o que a Data API do Supabase expõe).
-- Roda como o papel `migrador`, com search_path = pg_catalog: nenhuma função ou operador criado pelo projeto entra.
-- Saída: uma linha por ocorrência, `chave<TAB>objeto`, em ordem — a mesma ordem em toda rodada (resumo determinístico).

select chave, objeto
from (
  -- tabela_sem_rls (crítico): tabela comum ou particionada sem a regra por linha ligada
  select 'tabela_sem_rls' as chave, n.nspname || '.' || c.relname as objeto
  from pg_catalog.pg_class c
  join pg_catalog.pg_namespace n on n.oid = c.relnamespace
  where n.nspname = 'public'
    and c.relkind in ('r', 'p')
    and not c.relrowsecurity

  union all

  -- politica_aberta (crítico): política permissiva para anon, authenticated ou public com condição `true`
  select distinct 'politica_aberta', p.schemaname || '.' || p.tablename || ' (' || p.policyname || ')'
  from pg_catalog.pg_policies p
  where p.schemaname = 'public'
    and p.permissive = 'PERMISSIVE'
    and p.roles && array['anon', 'authenticated', 'public']::name[]
    and (pg_catalog.btrim(pg_catalog.lower(coalesce(p.qual, ''))) in ('true', '(true)')
         or pg_catalog.btrim(pg_catalog.lower(coalesce(p.with_check, ''))) in ('true', '(true)'))

  union all

  -- grant_escrita_anon (alto): anon pode inserir, alterar ou apagar na tabela
  select 'grant_escrita_anon', n.nspname || '.' || c.relname
  from pg_catalog.pg_class c
  join pg_catalog.pg_namespace n on n.oid = c.relnamespace
  where n.nspname = 'public'
    and c.relkind in ('r', 'p', 'v', 'm', 'f')
    and pg_catalog.has_table_privilege('anon', c.oid, 'INSERT,UPDATE,DELETE')

  union all

  -- definer_sem_search_path (alto): função security definer sem search_path fixo
  select 'definer_sem_search_path',
         n.nspname || '.' || p.proname || '(' || pg_catalog.pg_get_function_identity_arguments(p.oid) || ')'
  from pg_catalog.pg_proc p
  join pg_catalog.pg_namespace n on n.oid = p.pronamespace
  where n.nspname = 'public'
    and p.prosecdef
    and not exists (
      select 1 from pg_catalog.unnest(coalesce(p.proconfig, array[]::text[])) as cfg(item)
      where cfg.item like 'search\_path=%'
    )
) achados
order by chave collate "C", objeto collate "C";
