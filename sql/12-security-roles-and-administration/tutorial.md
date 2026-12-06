# 12 - Security, Roles and Administration: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who want to understand who can do what inside PostgreSQL, how to back it up, and how to answer security and operations interview questions.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** examples run on the shared dataset as a superuser on a practice database; role names are created and then removed at the end.
> Practice questions for this section live in the [README](README.md).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql` as the `postgres` superuser, on a practice database. `SET ROLE name;` makes your session behave like another role until `RESET ROLE;`.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with chapter 10 below.

## Table of contents

- [0. Setup](#0-setup)
- [1. Roles: users and groups (Beginner)](#1-roles-users-and-groups-beginner)
- [2. GRANT, REVOKE and table privileges (Beginner)](#2-grant-revoke-and-table-privileges-beginner)
- [3. Column-level privileges (Intermediate)](#3-column-level-privileges-intermediate)
- [4. Default privileges and the PUBLIC role (Intermediate)](#4-default-privileges-and-the-public-role-intermediate)
- [5. Row-level security (Intermediate)](#5-row-level-security-intermediate)
- [6. Authentication and pg_hba.conf (Intermediate)](#6-authentication-and-pg_hbaconf-intermediate)
- [7. Backups with pg_dump and pg_restore (Intermediate)](#7-backups-with-pg_dump-and-pg_restore-intermediate)
- [8. Physical backups, PITR, replication and pooling (Advanced)](#8-physical-backups-pitr-replication-and-pooling-advanced)
- [9. SQL injection and parameterized queries (Advanced)](#9-sql-injection-and-parameterized-queries-advanced)
- [10. Solving this section's programming problems](#10-solving-this-sections-programming-problems)
- [11. Interview Q&A](#11-interview-qa)
- [12. Cheat sheet, common mistakes and further reading](#12-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md) (`\i schema.sql`). Re-running `schema.sql` drops and recreates the seven tables and resets all data, but it does **not** remove roles.

> [!WARNING]
> Roles belong to the whole PostgreSQL **cluster**, not to one database. Roles you create here also exist in every other database on the same server. Always clean them up: `DROP OWNED BY role;` then `DROP ROLE role;` (shown at the end of chapter 9 and chapter 10).

## 1. Roles: users and groups (Beginner)

### 1.1 Analogy: badges at a building

A **role** is a *badge*. A badge can open some doors (privileges), it may be allowed to enter the building at all (`LOGIN`), and it can be handed to a person or to a whole team. PostgreSQL does not distinguish users from groups:

- a **user** is a role with the `LOGIN` attribute;
- a **group** is a role (usually `NOLOGIN`) that other roles are made members of;
- `CREATE USER` is just `CREATE ROLE ... LOGIN`; `CREATE GROUP` is an old alias for `CREATE ROLE`.

```sql
CREATE ROLE sam LOGIN PASSWORD 'sam_pw';
CREATE ROLE maya LOGIN PASSWORD 'maya_pw';
CREATE ROLE readers NOLOGIN;
GRANT readers TO maya;

SELECT rolname, rolcanlogin, rolsuper
FROM pg_roles
WHERE rolname IN ('sam', 'maya', 'readers')
ORDER BY rolname;
```

```output
CREATE ROLE
CREATE ROLE
CREATE ROLE
GRANT ROLE
 rolname | rolcanlogin | rolsuper
---------+-------------+----------
 maya    | t           | f
 readers | f           | f
 sam     | t           | f
(3 rows)
```

Important role attributes: `SUPERUSER` (bypasses all checks, give it very sparingly), `CREATEDB`, `CREATEROLE`, `LOGIN`, `REPLICATION`, `BYPASSRLS`, `CONNECTION LIMIT`, `VALID UNTIL`.

Who am I? `session_user` is who logged in; `current_user` is whoever the session is currently acting as:

```sql
SELECT session_user, current_user;
SET ROLE sam;
SELECT session_user, current_user;
RESET ROLE;
```

```output
 session_user | current_user
--------------+--------------
 postgres     | postgres
(1 row)

SET
 session_user | current_user
--------------+--------------
 postgres     | sam
(1 row)

RESET
```

In real life you would connect as the new role: `psql -U sam -d practice` (and the server checks `pg_hba.conf`, chapter 6). `SET ROLE` is the quick way to test it from your superuser session.

Group membership and inheritance:

```sql
SELECT pg_has_role('maya', 'readers', 'member') AS maya_in_readers,
       pg_has_role('sam',  'readers', 'member') AS sam_in_readers;
```

```output
 maya_in_readers | sam_in_readers
-----------------+----------------
 t               | f
(1 row)
```

By default members **inherit** the privileges of the groups they belong to (`INHERIT`). `GRANT readers TO maya WITH INHERIT FALSE` (PostgreSQL 16) makes maya use them only after `SET ROLE readers`.

> [!WARNING]
> **Common mistake:** creating every account as a superuser "to make it work". Superusers ignore all privileges and row-level security. Give applications ordinary roles with exact grants.

**Your turn:** create a group `writers` (no login), add `sam` to it and check the membership with `pg_has_role`.

<details>
<summary>Answer</summary>

```sql
CREATE ROLE writers NOLOGIN;
GRANT writers TO sam;
SELECT pg_has_role('sam', 'writers', 'member') AS sam_in_writers;
```

```output
CREATE ROLE
GRANT ROLE
 sam_in_writers
----------------
 t
(1 row)
```

</details>

## 2. GRANT, REVOKE and table privileges (Beginner)

### 2.1 Analogy: giving keys, and taking them back

`GRANT` hands a role a key; `REVOKE` takes it back. A new role has almost no keys, so everything is denied until granted. This is the **principle of least privilege**: give each role only the access it needs for its job, nothing more, so that a bug, a stolen password or an SQL injection can do limited damage.

```text
GRANT privilege [, ...] ON object TO role [, ...] [WITH GRANT OPTION];
REVOKE privilege [, ...] ON object FROM role [, ...];
```

Common table privileges:

| Privilege | Allows |
|-----------|--------|
| `SELECT` | Read rows (also needed to use a column in `WHERE` of `UPDATE`/`DELETE`) |
| `INSERT` | Add rows |
| `UPDATE` | Change rows |
| `DELETE` | Remove rows |
| `TRUNCATE` | Empty the table |
| `REFERENCES` | Create a foreign key pointing at the table |
| `TRIGGER` | Create triggers on the table |

```sql
SET ROLE sam;
SELECT count(*) FROM products;
RESET ROLE;
```

```output
SET
ERROR:  permission denied for table products
RESET
```

```sql
GRANT SELECT ON products TO sam;

SET ROLE sam;
SELECT product_name, price FROM products WHERE price > 100 ORDER BY price;
INSERT INTO products VALUES (6, 'Lamp', 'Furniture', 40);
RESET ROLE;
```

```output
GRANT
SET
 product_name |  price
--------------+---------
 Chair        |  150.00
 Desk         |  300.00
 Laptop       | 1000.00
(3 rows)

ERROR:  permission denied for table products
RESET
```

Grant what is needed and look at the result with `\dp` (the access privileges column reads `role=privileges/grantor`, where `r` is read, `a` append, `w` update, `d` delete):

```sql
GRANT INSERT, UPDATE ON products TO sam;
REVOKE UPDATE ON products FROM sam;
\dp products
```

```output
GRANT
REVOKE
                                  Access privileges
 Schema |   Name   | Type  |     Access privileges     | Column privileges | Policies
--------+----------+-------+---------------------------+-------------------+----------
 public | products | table | postgres=arwdDxt/postgres+|                   |
        |          |       | sam=ar/postgres           |                   |
(1 row)
```

A privilege can also be checked in code without trying it:

```sql
SELECT has_table_privilege('sam', 'products', 'SELECT') AS can_select,
       has_table_privilege('sam', 'products', 'UPDATE') AS can_update,
       has_table_privilege('sam', 'products', 'INSERT') AS can_insert;
```

```output
 can_select | can_update | can_insert
------------+------------+------------
 t          | f          | t
(1 row)
```

Privileges go beyond tables: `USAGE` on schemas and sequences, `EXECUTE` on functions, `CONNECT` and `CREATE` on databases. Using an object needs `USAGE` on its schema too. `GRANT ... ON ALL TABLES IN SCHEMA public TO role` covers existing tables only.

> [!WARNING]
> **Common mistake:** `REVOKE` only removes privileges granted **directly**. If `sam` still has access, check group membership and `PUBLIC`: `REVOKE ... FROM sam` does not undo `GRANT ... TO readers` or `TO PUBLIC`.

**Your turn:** give the group `readers` read access to `customers` and prove that maya (a member) can read it but sam (not a member) cannot.

<details>
<summary>Answer</summary>

```sql
GRANT SELECT ON customers TO readers;

SET ROLE maya;
SELECT count(*) AS maya_sees FROM customers;
RESET ROLE;

SET ROLE sam;
SELECT count(*) AS sam_sees FROM customers;
RESET ROLE;
```

```output
GRANT
SET
 maya_sees
-----------
         5
(1 row)

RESET
SET
ERROR:  permission denied for table customers
RESET
```

</details>

## 3. Column-level privileges (Intermediate)

### 3.1 Analogy: a redacted document

A column privilege is a **redacted document**: the reader sees the allowed columns and a black bar over the rest. Grant `SELECT (col1, col2)` (or `INSERT`/`UPDATE` on specific columns) to expose only what a role needs, for example hiding emails or salaries.

```sql
SELECT has_column_privilege('maya', 'customers', 'email', 'SELECT') AS before_revoke;

REVOKE ALL ON customers FROM readers;
GRANT SELECT (customer_id, name) ON customers TO readers;

SET ROLE maya;
SELECT name FROM customers ORDER BY customer_id;
SELECT email FROM customers;
RESET ROLE;
```

```output
 before_revoke
---------------
 t
(1 row)

REVOKE
GRANT
SET
 name
------
 Ann
 Ben
 Cara
 Dan
 Eli
(5 rows)

ERROR:  permission denied for table customers
RESET
```

`SELECT *` also fails, because it asks for every column:

```sql
SET ROLE maya;
SELECT * FROM customers;
RESET ROLE;
```

```output
SET
ERROR:  permission denied for table customers
RESET
```

Column privileges are listed in the "Column privileges" column of `\dp customers` and in `information_schema.column_privileges`.

> [!WARNING]
> **Common mistake:** granting table-level `SELECT` after granting column privileges. A table-level grant covers all columns, so the hidden column becomes visible again. For column-hiding that is easy to maintain, a view (section 10) exposing the allowed columns is often clearer.

**Your turn:** let `readers` also see `city`, and show `maya` selecting `name` and `city`.

<details>
<summary>Answer</summary>

```sql
GRANT SELECT (city) ON customers TO readers;

SET ROLE maya;
SELECT name, city FROM customers ORDER BY customer_id;
RESET ROLE;
```

```output
GRANT
SET
 name |   city
------+----------
 Ann  | New York
 Ben  | Chicago
 Cara | New York
 Dan  | Boston
 Eli  | Chicago
(5 rows)

RESET
```

</details>

## 4. Default privileges and the PUBLIC role (Intermediate)

### 4.1 Analogy: the lobby that everyone may enter

`PUBLIC` is not a role you create; it is a **pseudo-role meaning "everyone"**, like the building lobby. Out of the box PostgreSQL gives `PUBLIC`: `CONNECT` and `TEMPORARY` on databases, `EXECUTE` on functions and procedures, and `USAGE` on languages and types. Since PostgreSQL 15 it no longer gets `CREATE` on the `public` schema. Tables get no `PUBLIC` access.

```sql
SET ROLE sam;
CREATE TABLE sams_table (id INT);
RESET ROLE;
```

```output
SET
ERROR:  permission denied for schema public at character 14
RESET
```

Hardening a database typically includes `REVOKE ALL ON DATABASE db FROM PUBLIC;`, `REVOKE EXECUTE ON FUNCTION f(...) FROM PUBLIC;` for sensitive functions, then granting back to specific roles.

### 4.2 ALTER DEFAULT PRIVILEGES: grants for tables that do not exist yet

`GRANT ... ON ALL TABLES` affects only tables that exist now. Default privileges are a **standing instruction**: "whenever *I* create a table in this schema, give the reader group SELECT automatically".

```sql
CREATE TABLE before_default (id INT);

ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO readers;

CREATE TABLE after_default (id INT);

SELECT has_table_privilege('readers', 'before_default', 'SELECT') AS old_table,
       has_table_privilege('readers', 'after_default',  'SELECT') AS new_table;
```

```output
CREATE TABLE
ALTER DEFAULT PRIVILEGES
CREATE TABLE
 old_table | new_table
-----------+-----------
 f         | t
(1 row)
```

Default privileges apply to objects created later **by the role that ran the command** (or `FOR ROLE other`), and they do not alter existing tables.

```sql
SELECT defaclrole::regrole AS creator, defaclobjtype AS objtype, defaclacl
FROM pg_default_acl;
```

```output
 creator  | objtype |      defaclacl
----------+---------+----------------------
 postgres | r       | {readers=r/postgres}
(1 row)
```

> [!WARNING]
> **Common mistake:** expecting default privileges to affect tables created by a different user. Run `ALTER DEFAULT PRIVILEGES FOR ROLE owner_role ...` for each role that creates tables (migrations user, for instance).

**Your turn:** which of `before_default` and `after_default` could `maya` (a member of `readers`) read, and how would you fix the other?

<details>
<summary>Answer</summary>

Only `after_default`. Fix the old table with `GRANT SELECT ON before_default TO readers;` or, for all existing tables, `GRANT SELECT ON ALL TABLES IN SCHEMA public TO readers;`.

```sql
GRANT SELECT ON before_default TO readers;
SELECT has_table_privilege('maya', 'before_default', 'SELECT') AS maya_can_read;
```

```output
GRANT
 maya_can_read
---------------
 t
(1 row)
```

</details>

## 5. Row-level security (Intermediate)

### 5.1 Analogy: a hotel key card that opens only your room

Table privileges answer "can this role read the table?". **Row-level security (RLS)** answers "which *rows* can it see?", like a key card that opens only your own room in a shared corridor. Steps:

1. `ALTER TABLE t ENABLE ROW LEVEL SECURITY;`
2. `CREATE POLICY name ON t [FOR command] [TO roles] USING (visible rows) [WITH CHECK (allowed new rows)];`

With RLS enabled and **no policy**, ordinary roles see **no rows** (default deny). `USING` filters existing rows for `SELECT`/`UPDATE`/`DELETE`; `WITH CHECK` validates rows being inserted or produced by an update.

We practise on a copy of `orders` owned by a separate role (explained below):

```sql
CREATE ROLE app_owner NOLOGIN;
CREATE TABLE rls_orders AS SELECT * FROM orders;
ALTER TABLE rls_orders OWNER TO app_owner;
GRANT SELECT, INSERT ON rls_orders TO sam;
ALTER TABLE rls_orders ENABLE ROW LEVEL SECURITY;

SET ROLE sam;
SELECT count(*) AS rows_seen_without_policy FROM rls_orders;
RESET ROLE;
```

```output
CREATE ROLE
SELECT 8
ALTER TABLE
GRANT
ALTER TABLE
SET
 rows_seen_without_policy
--------------------------
                        0
(1 row)

RESET
```

A common real-world pattern is a policy based on a session setting the application sets after login (a stand-in for "the current customer"):

```sql
CREATE POLICY own_orders ON rls_orders
    TO sam
    USING      (customer_id = current_setting('app.customer_id', true)::int)
    WITH CHECK (customer_id = current_setting('app.customer_id', true)::int);

SET ROLE sam;
SET app.customer_id = '2';
SELECT order_id, customer_id, status FROM rls_orders ORDER BY order_id;
INSERT INTO rls_orders VALUES (20, 2, '2024-07-01', 'shipped');
INSERT INTO rls_orders VALUES (21, 1, '2024-07-01', 'shipped');
RESET ROLE;
```

```output
CREATE POLICY
SET
SET
 order_id | customer_id |  status
----------+-------------+-----------
        3 |           2 | delivered
        6 |           2 | delivered
(2 rows)

INSERT 0 1
ERROR:  new row violates row-level security policy for table "rls_orders"
RESET
```

The second insert violated `WITH CHECK`: sam, acting for customer 2, cannot create a row for customer 1.

Several `PERMISSIVE` policies on a table are combined with **OR**; a `RESTRICTIVE` policy (`CREATE POLICY ... AS RESTRICTIVE`) is combined with **AND** on top.

### 5.2 Who bypasses RLS?

| Role | Bypasses RLS? |
|------|---------------|
| Superuser | Always |
| Role with the `BYPASSRLS` attribute | Always |
| Table owner | Yes, unless the table has `FORCE ROW LEVEL SECURITY` |
| Everyone else | No, policies apply |

```sql
SET ROLE app_owner;
SELECT count(*) AS owner_sees FROM rls_orders;
RESET ROLE;

SELECT count(*) AS superuser_sees FROM rls_orders;

ALTER TABLE rls_orders FORCE ROW LEVEL SECURITY;

SET ROLE app_owner;
SELECT count(*) AS owner_sees_when_forced FROM rls_orders;
RESET ROLE;

SELECT count(*) AS superuser_still_sees FROM rls_orders;
```

```output
SET
 owner_sees
------------
          9
(1 row)

RESET
 superuser_sees
----------------
              9
(1 row)

ALTER TABLE
SET
 owner_sees_when_forced
------------------------
                      0
(1 row)

RESET
 superuser_still_sees
----------------------
                    9
(1 row)
```

> [!WARNING]
> **Common mistake:** testing RLS as the superuser or table owner and concluding "it does not work". Always test as the restricted role (`SET ROLE`). Also remember that RLS does not apply to foreign key checks and referential actions (they bypass it), and views run with the view owner's rights unless created `WITH (security_invoker = true)`.

**Your turn:** reset `app.customer_id` to customer 1 and show how many rows `sam` sees.

<details>
<summary>Answer</summary>

```sql
SET ROLE sam;
SET app.customer_id = '1';
SELECT count(*) AS ann_orders FROM rls_orders;
RESET ROLE;
```

```output
SET
SET
 ann_orders
------------
          3
(1 row)

RESET
```

</details>

## 6. Authentication and pg_hba.conf (Intermediate)

### 6.1 Analogy: the reception desk rules

Privileges control what you may do **inside**; `pg_hba.conf` (host-based authentication) is the **reception desk** deciding whether you may come in at all, and how you prove who you are. The server reads rules top to bottom and the **first matching rule wins**. Each rule has: connection type, database, role, client address, authentication method.

```text
# TYPE   DATABASE  USER   ADDRESS         METHOD
local    all       postgres                peer
host     all       all    127.0.0.1/32    scram-sha-256
host     app_db    app    10.0.0.0/24     scram-sha-256
hostssl  all       all    0.0.0.0/0       scram-sha-256
host     all       all    0.0.0.0/0       reject
```

Common methods: `scram-sha-256` (password, recommended), `md5` (legacy), `peer` (OS user name over a Unix socket), `cert` (client TLS certificate), `trust` (no check, only for throwaway setups), `reject`.

As a superuser you can inspect the rules the server loaded (the output differs per installation; this is the Docker image's default):

```sql
SHOW hba_file;

SELECT line_number, type, database, user_name, address, auth_method
FROM pg_hba_file_rules
ORDER BY line_number;
```

```output
               hba_file
--------------------------------------
 /var/lib/postgresql/data/pg_hba.conf
(1 row)

 line_number | type  |   database    | user_name |  address  |  auth_method
-------------+-------+---------------+-----------+-----------+---------------
         117 | local | {all}         | {all}     |           | trust
         119 | host  | {all}         | {all}     | 127.0.0.1 | trust
         121 | host  | {all}         | {all}     | ::1       | trust
         124 | local | {replication} | {all}     |           | trust
         125 | host  | {replication} | {all}     | 127.0.0.1 | trust
         126 | host  | {replication} | {all}     | ::1       | trust
         128 | host  | {all}         | {all}     | all       | scram-sha-256
(7 rows)
```

After editing `pg_hba.conf`, reload without restarting: `SELECT pg_reload_conf();`. A role must satisfy both: a matching `pg_hba.conf` rule **and** the privileges granted in SQL (plus `CONNECT` on the database).

> [!WARNING]
> **Common mistake:** putting a broad `host all all 0.0.0.0/0 trust` rule first. Because the first match wins, it silently overrides every stricter rule below it. Also, a wrong password and "no pg_hba.conf entry for host" are different errors: the second is a rule problem, not a password problem.

**Your turn:** which method would you choose for an application connecting over the network, and why?

<details>
<summary>Answer</summary>

`hostssl ... scram-sha-256`: TLS protects the traffic, and SCRAM never sends the password (or a replayable hash) and stores only a salted verifier.

</details>

## 7. Backups with pg_dump and pg_restore (Intermediate)

### 7.1 Analogy: photocopying the contents versus cloning the whole filing room

A **logical backup** is a *recipe to rebuild* the data: `CREATE TABLE` statements and rows (as `COPY` or `INSERT`). It is portable across versions and platforms and can restore a single table, but restore time grows with data size. A **physical backup** copies the actual data files (like cloning the filing room), is faster to restore and supports point-in-time recovery (chapter 8), but is tied to the major version and the whole cluster.

`pg_dump` makes a logical backup of **one database**; `pg_restore` loads custom/directory/tar-format dumps; plain SQL dumps are loaded with `psql`. These are shell commands, not SQL. Substitute your own database name (here `practice`; the commands below were verified inside a PostgreSQL 16 container).

Dump the whole database as plain SQL, or just its structure:

```bash
pg_dump -U postgres -d practice -f practice.sql
pg_dump -U postgres -d practice --schema-only -f practice_schema.sql
```

The recommended format is **custom** (`-Fc`): compressed, selective and restorable in parallel. Directory format (`-Fd`) also allows parallel dump with `-j`.

```bash
pg_dump -U postgres -d practice -Fc -f practice.dump
pg_restore -l practice.dump | head -n 8
```

```output
;
; Archive created at 2026-12-06 02:18:48 UTC
;     dbname: practice
;     TOC Entries: 40
;     Compression: gzip
;     Dump Version: 1.15-0
;     Format: CUSTOM
;     Integer: 4 bytes
```

Restore into a fresh database (create it first; `pg_restore` does not create it unless you pass `-C`):

```bash
createdb -U postgres practice_copy
pg_restore -U postgres -d practice_copy practice.dump
psql -U postgres -d practice_copy -c "SELECT count(*) AS customers FROM customers;"
```

```output
 customers
-----------
         5
(1 row)
```

Useful switches: `--data-only`, `--schema-only`, `--table=name` (repeatable), `--exclude-table=name`, `--inserts` (portable `INSERT` statements instead of `COPY`), `--clean --if-exists` (drop objects before recreating), `-j N` (parallel restore of custom/directory dumps), `-Fp|-Fc|-Fd|-Ft`. Roles and tablespaces live outside any one database; dump them with `pg_dumpall --globals-only`.

The README's problem 4 uses `--column-inserts` for a single table (the `grep` keeps only the data rows; without it the dump also prints comments and `SET` lines):

```bash
pg_dump -U postgres -d practice --table=customers --data-only --column-inserts | grep '^INSERT'
```

```output
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (1, 'Ann', 'New York', 'ann@example.com', '2024-01-05');
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (2, 'Ben', 'Chicago', 'ben@example.com', '2024-01-20');
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (3, 'Cara', 'New York', NULL, '2024-02-10');
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (4, 'Dan', 'Boston', 'dan@example.com', '2024-03-01');
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (5, 'Eli', 'Chicago', 'eli@example.com', '2024-03-15');
```

> [!WARNING]
> **Common mistake:** assuming a dump contains users. `pg_dump` skips roles (and passwords), so restoring on a new server fails with "role does not exist" for `GRANT` and ownership lines unless you restore `pg_dumpall --globals-only` first. And never treat an untested backup as a backup: restore it somewhere regularly.

**Your turn:** write the command that dumps only the **structure** of the `orders` and `payments` tables from `practice` to `shop_schema.sql`.

<details>
<summary>Answer</summary>

```bash
pg_dump -U postgres -d practice --schema-only --table=orders --table=payments -f shop_schema.sql
```

</details>

## 8. Physical backups, PITR, replication and pooling (Advanced)

### 8.1 Physical backups and point-in-time recovery (PITR)

Every change PostgreSQL makes is first written to the **write-ahead log (WAL)**. A **base backup** (`pg_basebackup`) copies the data directory; **WAL archiving** copies each finished WAL segment to safe storage. To recover, you restore the base backup, then **replay archived WAL up to a chosen moment**: just before the accidental `DROP TABLE`. It is like restoring last night's photo of a document, then replaying the edit log until 10:59.

```bash
pg_basebackup -U postgres -D /backups/base -Fp -X stream
ls /backups/base
```

```output
backup_label
backup_manifest
base
global
pg_hba.conf
pg_wal
PG_VERSION
postgresql.conf
(abridged: the rest of the data directory files)
```

Settings involved (inspect them from SQL):

```sql
SELECT name, setting
FROM pg_settings
WHERE name IN ('wal_level', 'archive_mode', 'archive_command', 'max_wal_senders')
ORDER BY name;
```

```output
      name       |  setting
-----------------+------------
 archive_command | (disabled)
 archive_mode    | off
 max_wal_senders | 10
 wal_level       | replica
(4 rows)
```

To enable archiving you set `archive_mode = on` and an `archive_command` that copies `%p` (the segment path) to a safe place. To recover, put a `restore_command` and a target in the configuration and create the file `recovery.signal`:

```text
restore_command = 'cp /archive/%f "%p"'
recovery_target_time = '2024-06-01 10:59:00'
recovery_target_action = 'promote'
```

### 8.2 Streaming versus logical replication

| | Streaming (physical) replication | Logical replication |
|---|----------------------------------|---------------------|
| What is sent | WAL bytes (a byte-for-byte copy of the cluster) | Decoded row changes per table (`INSERT`/`UPDATE`/`DELETE`) |
| Granularity | Whole cluster | Selected tables (publications) |
| Standby | Read-only hot standby, same major version | Writable independent database, can differ in version or schema |
| Uses | High availability, read replicas, failover | Zero-downtime upgrades, partial copies, data integration |
| Requires | `wal_level = replica` | `wal_level = logical` |

Logical replication is configured with a **publication** on the source and a **subscription** on the target. Creating a publication is plain SQL:

```sql
CREATE PUBLICATION pub_customers FOR TABLE customers;
SELECT pubname, puballtables, pubinsert, pubupdate, pubdelete FROM pg_publication;
DROP PUBLICATION pub_customers;
```

```output
WARNING:  wal_level is insufficient to publish logical changes
CREATE PUBLICATION
    pubname    | puballtables | pubinsert | pubupdate | pubdelete
---------------+--------------+-----------+-----------+-----------
 pub_customers | f            | t         | t         | t
(1 row)

DROP PUBLICATION
```

### 8.3 Connection pooling with PgBouncer

Each PostgreSQL connection is a separate server process using memory (several MB), so thousands of client connections hurt performance. A **pooler** like PgBouncer sits between application and database and **multiplexes many client connections over a few server connections**, like a restaurant host seating many parties at few tables.

```sql
SHOW max_connections;
```

```output
 max_connections
-----------------
 100
(1 row)
```

Pool modes: `session` (a server connection per client session), `transaction` (a server connection only during a transaction: best throughput, but session features such as `SET`, `LISTEN`, advisory session locks and prepared statements need care), and `statement`. It also smooths connection storms and lets you restart the database briefly without dropping clients.

> [!WARNING]
> **Common mistake:** raising `max_connections` to "fix" connection errors. More processes means more memory and contention; use a pooler and size the pool near the number of CPU cores times a small factor.

**Your turn:** which backup type can restore the database to "yesterday at 14:30", and which tool takes the first part of it?

<details>
<summary>Answer</summary>

A physical backup combined with archived WAL (PITR). `pg_basebackup` takes the base backup; WAL archiving supplies the log replayed to the target time.

</details>

## 9. SQL injection and parameterized queries (Advanced)

### 9.1 Analogy: the form letter with a blank to fill in

SQL injection happens when user input is glued into the query text, so the input can become *code*. Imagine a form letter "Dear ____, please give the keys to ____": if the name filled in is "Bob and also the safe key", the instruction changes. **Parameterized queries** send the query text and the values separately, so a value can only ever be data.

Here is a vulnerable function that concatenates input:

```sql
CREATE FUNCTION unsafe_lookup(p_name TEXT) RETURNS SETOF customers
LANGUAGE plpgsql AS $$
BEGIN
    RETURN QUERY EXECUTE 'SELECT * FROM customers WHERE name = ''' || p_name || '''';
END;
$$;

SELECT customer_id, name FROM unsafe_lookup('Ann');
SELECT customer_id, name FROM unsafe_lookup('x'' OR ''1''=''1') ORDER BY customer_id;
```

```output
CREATE FUNCTION
 customer_id | name
-------------+------
           1 | Ann
(1 row)

 customer_id | name
-------------+------
           1 | Ann
           2 | Ben
           3 | Cara
           4 | Dan
           5 | Eli
(5 rows)
```

The malicious input `x' OR '1'='1` turned the `WHERE` clause into a condition that is always true, leaking every row. Stacked statements, `UNION SELECT` and comment tricks work the same way in applications that allow them.

The safe versions:

```sql
CREATE FUNCTION safe_lookup(p_name TEXT) RETURNS SETOF customers
LANGUAGE plpgsql AS $$
BEGIN
    RETURN QUERY EXECUTE 'SELECT * FROM customers WHERE name = $1' USING p_name;
END;
$$;

SELECT customer_id, name FROM safe_lookup('x'' OR ''1''=''1');
SELECT customer_id, name FROM safe_lookup('Ann');
```

```output
CREATE FUNCTION
 customer_id | name
-------------+------
(0 rows)

 customer_id | name
-------------+------
           1 | Ann
(1 row)
```

At the SQL level the same idea is a prepared statement; client libraries expose it as placeholders (`$1`, `%s`, `?`) with separate parameters:

```sql
PREPARE find_customer(TEXT) AS SELECT customer_id, name FROM customers WHERE name = $1;
EXECUTE find_customer('x'' OR ''1''=''1');
EXECUTE find_customer('Ben');
DEALLOCATE find_customer;
```

```output
PREPARE
 customer_id | name
-------------+------
(0 rows)

 customer_id | name
-------------+------
           2 | Ben
(1 row)

DEALLOCATE
```

When you cannot use parameters (dynamic table or column names) quote identifiers and literals properly with `format('%I', ident)` and `format('%L', literal)`, or `quote_ident` and `quote_literal`:

```sql
SELECT format('SELECT * FROM %I WHERE name = %L', 'customers', 'O''Brien') AS safe_sql;
```

```output
                    safe_sql
-------------------------------------------------
 SELECT * FROM customers WHERE name = 'O''Brien'
(1 row)
```

Defence in depth: parameterized queries everywhere, a least-privilege application role (an injection can then only do what the role can do), input validation, and `SECURITY DEFINER` functions written with a fixed `search_path`.

> [!WARNING]
> **Common mistake:** believing that escaping quotes by hand or using an ORM makes you immune. ORMs are safe only when you use their parameter binding; raw SQL fragments concatenated into them are as dangerous as before.

**Your turn:** what does `safe_lookup('Ann'' OR 1=1')` return and why?

<details>
<summary>Answer</summary>

```sql
SELECT count(*) AS rows_found FROM safe_lookup('Ann'' OR 1=1');
```

```output
 rows_found
------------
          0
(1 row)
```

No rows: the whole string is compared as a customer **name**; it is never parsed as SQL.

</details>

Clean up everything created by the concept chapters (roles are cluster-wide, so do not skip this):

```sql
DROP OWNED BY sam, maya, readers, writers, app_owner;
DROP ROLE sam, maya, readers, writers, app_owner;
```

```output
DROP OWNED
DROP ROLE
```

## 10. Solving this section's programming problems

The solutions use the role `analyst`; the final block removes it. Run everything as a superuser.

### 1. Create a Read-Only Role and Show That Writes Are Denied

**Hints.**
- `CREATE ROLE analyst NOLOGIN;` creates a role that cannot connect directly but can be switched to.
- `GRANT SELECT ON customers TO analyst;`
- `SET ROLE analyst;` then run the statements; use `RESET ROLE;` afterwards.

**Edge cases.** The error text is `permission denied for table customers`; id 6 is free, so the denial comes from privileges, not from a constraint. A superuser's own session would always succeed; that is why you must `SET ROLE`.

<details>
<summary>Reference solution</summary>

```sql
CREATE ROLE analyst NOLOGIN;
GRANT SELECT ON customers TO analyst;

SET ROLE analyst;
SELECT count(*) FROM customers;
INSERT INTO customers VALUES (6, 'Fay', 'Denver', 'fay@example.com', '2024-07-01');
RESET ROLE;
```

```output
CREATE ROLE
GRANT
SET
 count
-------
     5
(1 row)

ERROR:  permission denied for table customers
RESET
```

</details>

### 2. Hide the Email Column From a Role Using Column Privileges

**Hints.**
- `REVOKE ALL ON customers FROM analyst;` removes the table-level grant.
- `GRANT SELECT (customer_id, name) ON customers TO analyst;` grants only two columns.
- Selecting any other column, or `*`, is denied.

**Edge cases.** With only column privileges, `SELECT count(*) FROM customers` still works (it touches no columns). Granting table-level `SELECT` later would expose `email` again.

<details>
<summary>Reference solution</summary>

```sql
REVOKE ALL ON customers FROM analyst;
GRANT SELECT (customer_id, name) ON customers TO analyst;

SET ROLE analyst;
SELECT name FROM customers ORDER BY customer_id;
SELECT email FROM customers;
RESET ROLE;
```

```output
REVOKE
GRANT
SET
 name
------
 Ann
 Ben
 Cara
 Dan
 Eli
(5 rows)

ERROR:  permission denied for table customers
RESET
```

</details>

### 3. Restrict a Role to Non-Cancelled Orders With Row-Level Security

**Hints.**
- Table privilege first: `GRANT SELECT ON orders TO analyst;`
- `ALTER TABLE orders ENABLE ROW LEVEL SECURITY;`
- `CREATE POLICY ... ON orders FOR SELECT TO analyst USING (status <> 'cancelled');`
- Test as the role, not as the superuser.

**Edge cases.** Without any policy, RLS hides **all** rows from non-owners (count 0). `status` is `NOT NULL` here; if it could be `NULL`, `NULL <> 'cancelled'` is not true and those rows would be hidden too. The superuser still sees all 8 orders.

<details>
<summary>Reference solution</summary>

```sql
GRANT SELECT ON orders TO analyst;
ALTER TABLE orders ENABLE ROW LEVEL SECURITY;
CREATE POLICY analyst_non_cancelled ON orders
    FOR SELECT TO analyst
    USING (status <> 'cancelled');

SET ROLE analyst;
SELECT count(*) AS visible_orders FROM orders;
RESET ROLE;

SELECT count(*) AS superuser_sees FROM orders;
```

```output
GRANT
ALTER TABLE
CREATE POLICY
SET
 visible_orders
----------------
              7
(1 row)

RESET
 superuser_sees
----------------
              8
(1 row)
```

</details>

### 4. Export Only the Customers Table Data as INSERT Statements

**Hints.**
- `--table=customers` selects the table, `--data-only` skips `CREATE TABLE`, `--column-inserts` writes `INSERT` statements (with a column list) instead of `COPY`.
- Plain `--inserts` writes `INSERT INTO public.customers VALUES (...)` **without** a column list, which is shorter but breaks if the column order ever changes. Use `--column-inserts` to get the form shown in the README.

**Edge cases.** The README's sample line includes `(customer_id, name, city, email, signup_date)`; that form needs `--column-inserts` (plain `--inserts` omits the column list). The dump also contains `SET` lines and comments; pipe through `grep '^INSERT'` to see only the rows. Both insert forms are slower to restore than `COPY` but portable to other databases. Add `--rows-per-insert=1000` to batch rows.

<details>
<summary>Reference solution</summary>

```bash
pg_dump -U postgres -d practice --table=customers --data-only --column-inserts | grep '^INSERT'
```

```output
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (1, 'Ann', 'New York', 'ann@example.com', '2024-01-05');
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (2, 'Ben', 'Chicago', 'ben@example.com', '2024-01-20');
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (3, 'Cara', 'New York', NULL, '2024-02-10');
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (4, 'Dan', 'Boston', 'dan@example.com', '2024-03-01');
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (5, 'Eli', 'Chicago', 'eli@example.com', '2024-03-15');
```

</details>

### Practice tasks

**Create a group role and add members to it.** Hints: chapter 1 (`CREATE ROLE grp NOLOGIN; GRANT grp TO member;`). Grant privileges to the group, not to each person.

**Restore a dump into a fresh database with `pg_restore`.** Hints: chapter 7: `pg_dump -Fc`, `createdb`, then `pg_restore -d newdb file.dump`.

**Use `ALTER DEFAULT PRIVILEGES` so new tables are readable by `analyst`.**

<details>
<summary>Solution</summary>

```sql
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO analyst;

CREATE TABLE audit_notes (id INT);
SELECT has_table_privilege('analyst', 'audit_notes', 'SELECT') AS can_read_new_table;
```

```output
ALTER DEFAULT PRIVILEGES
CREATE TABLE
 can_read_new_table
--------------------
 t
(1 row)
```

</details>

Finally, remove the role and everything tied to it (policies and default privileges are dropped with the privileges):

```sql
ALTER TABLE orders DISABLE ROW LEVEL SECURITY;
DROP POLICY analyst_non_cancelled ON orders;
DROP OWNED BY analyst;
DROP ROLE analyst;
```

```output
ALTER TABLE
DROP POLICY
DROP OWNED
DROP ROLE
```

## 11. Interview Q&A

### Easy

**1. What is a role in PostgreSQL? How do users and groups relate to roles?**
A role is an identity that owns objects and holds privileges. There is no separate user or group type: a user is a role with `LOGIN`, a group is a role that other roles are members of (usually `NOLOGIN`). Membership lets privileges be inherited. Roles are cluster-wide. *Probe:* difference between `CREATE USER` and `CREATE ROLE` (`USER` implies `LOGIN`).

**2. What do `GRANT` and `REVOKE` do?**
`GRANT` gives a role privileges on an object (table, column, schema, function, database, sequence); `REVOKE` removes them. `WITH GRANT OPTION` lets the grantee pass them on. A new role has only the privileges given to `PUBLIC`. *Probe:* why `REVOKE` on a role may not take access away (group membership or `PUBLIC` still grants it).

**3. What is the principle of least privilege?**
Give every role the minimum access needed for its task and nothing more: separate roles for migrations, application and reporting, no superuser for applications, column or row restrictions for sensitive data. It limits damage from bugs, leaks and injection. *Probe:* "How would you set up an app role?" (non-owner login role, grants on specific tables, no `CREATE`, no DDL).

**4. What do `pg_dump` and `pg_restore` do?**
`pg_dump` creates a consistent logical backup of one database (SQL script or archive) while it is in use; `pg_restore` restores archive formats (custom, directory, tar), selectively and in parallel. Plain SQL dumps are replayed with `psql`. Roles come from `pg_dumpall --globals-only`. *Probe:* how to restore only one table (`pg_restore -t table`).

### Medium

**1. What are the common table privileges (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `REFERENCES`)?**
`SELECT` read, `INSERT` add, `UPDATE` modify (needs `SELECT` for a `WHERE` that reads columns), `DELETE` remove, `TRUNCATE` empty, `REFERENCES` create foreign keys to the table, `TRIGGER` create triggers. Table ownership grants all of them plus DDL. *Probe:* which privilege is needed for `UPDATE ... WHERE id = 5` (`UPDATE` and `SELECT`).

**2. What is column-level privilege control?**
Granting `SELECT`, `INSERT`, `UPDATE` or `REFERENCES` on specific columns, e.g. `GRANT SELECT (customer_id, name) ON customers TO analyst;`. Queries touching other columns (including `SELECT *`) fail with permission denied. A table-level grant overrides the limitation. *Probe:* alternatives (views, RLS).

**3. What is row-level security (RLS) and which roles bypass it?**
RLS restricts which rows a role can see or modify using policies (`USING` for existing rows, `WITH CHECK` for new rows) after `ALTER TABLE ... ENABLE ROW LEVEL SECURITY`. No policy means default deny. Bypassed by superusers, roles with `BYPASSRLS` and the table owner (unless `FORCE ROW LEVEL SECURITY`). *Probe:* permissive policies combine with OR, restrictive with AND; multi-tenant pattern with `current_setting`.

**4. What is `pg_hba.conf` and what is it used for?**
The host-based authentication file: ordered rules matching connection type, database, role and client address to an authentication method (`scram-sha-256`, `peer`, `cert`, `reject`, `trust`). First match wins; reload with `pg_reload_conf()`. It decides who may connect, while `GRANT` decides what they can do. *Probe:* "Error: no pg_hba.conf entry for host" meaning.

**5. What is the difference between logical and physical backups?**
Logical (`pg_dump`): SQL or archive of schema and data, portable across versions and platforms, can restore a subset, slower to restore, point-in-time snapshot. Physical (`pg_basebackup`, file-system snapshot): copy of data files, whole cluster, same major version, fast restore and, with WAL archiving, point-in-time recovery. *Probe:* which for a major version upgrade (logical, or `pg_upgrade`).

### Hard

**1. What is point-in-time recovery (PITR) and how does WAL archiving enable it?**
PITR restores a base backup and replays archived WAL up to a chosen time, transaction or named restore point, undoing mistakes such as an accidental `DELETE`. WAL archiving (`archive_mode`, `archive_command`) continuously saves completed WAL segments; recovery uses `restore_command`, `recovery_target_*` and `recovery.signal`. *Probe:* what happens if a WAL segment is missing (recovery stops at the gap), and how to test restores.

**2. What is streaming replication and how does it differ from logical replication?**
Streaming replication ships WAL to standbys that are exact binary copies of the whole cluster (read-only, same major version) for HA and read scaling. Logical replication decodes row changes and sends them per table via publications and subscriptions, allowing partial replication, different versions or schemas and writable subscribers. *Probe:* sync versus async (`synchronous_commit`), replication lag, which one for a zero-downtime major upgrade (logical).

**3. What does a connection pooler such as PgBouncer solve?**
Each PostgreSQL connection is a heavy process; poolers keep a small set of server connections and multiplex many client connections over them (session, transaction, statement modes), which reduces memory and context switching and absorbs connection spikes. Trade-offs in transaction mode: session state (`SET`, session advisory locks, `LISTEN`, some prepared statements) is not preserved. *Probe:* how to size the pool (about CPU cores times 2 to 4 plus I/O waits, not thousands).

**4. What is SQL injection and how do parameterized queries prevent it?**
Injection is untrusted input altering the structure of a query because it was concatenated into the SQL text. Parameterized (prepared) queries send the statement and the values separately, so values are never parsed as SQL. For dynamic identifiers use `format('%I')`/`quote_ident`, for literals `%L`; also apply least privilege and validation. *Probe:* show `' OR '1'='1`, explain why escaping by hand is fragile.

**5. What are default privileges (`ALTER DEFAULT PRIVILEGES`) and the `PUBLIC` role?**
Default privileges set the grants applied automatically to objects created in the future (by the current or a named role, optionally in one schema); they do not change existing objects. `PUBLIC` is the pseudo-role meaning every role: by default it has `CONNECT` and `TEMP` on databases, `EXECUTE` on functions and `USAGE` on types and languages (and, before PostgreSQL 15, `CREATE` on the `public` schema). Harden with `REVOKE ... FROM PUBLIC`. *Probe:* why a new function is callable by everyone, and how to prevent it.

## 12. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Task | Command |
|------|---------|
| Create login / group role | `CREATE ROLE u LOGIN PASSWORD '...';` / `CREATE ROLE g NOLOGIN;` |
| Add member | `GRANT g TO u;` |
| Act as a role | `SET ROLE r;` ... `RESET ROLE;` |
| Table grants | `GRANT SELECT, INSERT ON t TO r;` `REVOKE ... FROM r;` |
| Column grants | `GRANT SELECT (a, b) ON t TO r;` |
| Future tables | `ALTER DEFAULT PRIVILEGES IN SCHEMA s GRANT SELECT ON TABLES TO r;` |
| Row-level security | `ALTER TABLE t ENABLE ROW LEVEL SECURITY; CREATE POLICY p ON t TO r USING (...);` |
| Check a privilege | `SELECT has_table_privilege('r', 't', 'SELECT');` |
| See grants | `\dp t`, `\du` |
| Clean up a role | `DROP OWNED BY r; DROP ROLE r;` |
| Logical backup | `pg_dump -U postgres -Fc -d db -f db.dump` |
| Restore | `pg_restore -U postgres -d newdb db.dump` |
| Roles and tablespaces | `pg_dumpall --globals-only` |
| Physical backup | `pg_basebackup -D dir -X stream` |

**Common mistakes**

- Running applications as superuser or as the table owner (both bypass much of the security model).
- Testing grants and RLS as the superuser instead of with `SET ROLE`.
- Forgetting `USAGE` on the schema, or granting table `SELECT` and then wondering about column privileges.
- Dropping a role without `DROP OWNED BY` first ("role cannot be dropped because some objects depend on it").
- Believing `pg_dump` backs up roles, or never test-restoring a backup.
- Concatenating user input into SQL.
- Leaving `trust` rules at the top of `pg_hba.conf`.

**Further reading**

- [Database roles](https://www.postgresql.org/docs/current/user-manag.html)
- [Privileges](https://www.postgresql.org/docs/current/ddl-priv.html)
- [GRANT](https://www.postgresql.org/docs/current/sql-grant.html) and [ALTER DEFAULT PRIVILEGES](https://www.postgresql.org/docs/current/sql-alterdefaultprivileges.html)
- [Row security policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- [The pg_hba.conf file](https://www.postgresql.org/docs/current/auth-pg-hba-conf.html)
- [pg_dump](https://www.postgresql.org/docs/current/app-pgdump.html) and [pg_restore](https://www.postgresql.org/docs/current/app-pgrestore.html)
- [Backup and restore](https://www.postgresql.org/docs/current/backup.html) and [continuous archiving and PITR](https://www.postgresql.org/docs/current/continuous-archiving.html)
- [Log-shipping standby and streaming replication](https://www.postgresql.org/docs/current/warm-standby.html) and [logical replication](https://www.postgresql.org/docs/current/logical-replication.html)
- [Dynamic SQL and quoting in PL/pgSQL](https://www.postgresql.org/docs/current/plpgsql-statements.html#PLPGSQL-QUOTE-LITERAL-EXAMPLE)

Next: [13 - Database Design and Normalization](../13-database-design-and-normalization/tutorial.md)
