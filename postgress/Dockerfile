FROM postgres:16

COPY init-db-script.sh /docker-entrypoint-initdb.d/init-db.sh
COPY db_create.sql /sql_scripts/db_create.sql

RUN chmod +x /docker-entrypoint-initdb.d/init-db.sh
