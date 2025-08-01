import psycopg2
from psycopg2.extras import RealDictCursor
from core.config import Config


def get_connection():
    DB_CONFIG = {
        "host": Config().pg_config.pg_host,
        "port": Config().pg_config.pg_port,
        "database": Config().pg_config.pg_database,
        "user": Config().pg_config.pg_user,
        "password": Config().pg_config.pg_password,
    }
    return psycopg2.connect(**DB_CONFIG, cursor_factory=RealDictCursor)


def init_db():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS tb_agents (
                    id UUID DEFAULT gen_random_uuid () PRIMARY KEY,
                    name TEXT NOT NULL,
                    type TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(name)
                );

                INSERT INTO tb_agents (name, type)
                VALUES 
                    ('Data Agent', 'data_agent'),
                    ('Research Agent', 'research_agent'),
                    ('BizOps Agent', 'bizops_agent')
                ON CONFLICT (name) 
                DO UPDATE
                SET 
                    name = EXCLUDED.name,
                    type = EXCLUDED.type;
                """
            )
            conn.commit()


def get_all_agents():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM tb_agents ORDER BY created_at DESC;")
            return cur.fetchall()


def get_agent_by_id(agent_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM tb_agents WHERE id = %s;", (agent_id,))
            return cur.fetchone()
