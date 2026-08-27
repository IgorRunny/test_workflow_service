from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "block" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL,
    "name" VARCHAR(255) NOT NULL,
    "operation" VARCHAR(16) NOT NULL,
    "parameter" DOUBLE PRECISION NOT NULL
);
COMMENT ON COLUMN "block"."operation" IS 'ADD: add\nSUB: sub\nMUL: mul\nDIV: div\nPOW: pow\nROOT: root\nROUND: round';
        CREATE TABLE IF NOT EXISTS "workflow" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL,
    "name" VARCHAR(255) NOT NULL
);
        CREATE TABLE IF NOT EXISTS "workflow_step" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL,
    "position" INT NOT NULL,
    "block_id" INT NOT NULL REFERENCES "block" ("id") ON DELETE CASCADE,
    "workflow_id" INT NOT NULL REFERENCES "workflow" ("id") ON DELETE CASCADE,
    CONSTRAINT "uid_workflow_st_workflo_2a70f1" UNIQUE ("workflow_id", "position")
);
        CREATE TABLE IF NOT EXISTS "workflow_run" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL,
    "input_value" DOUBLE PRECISION NOT NULL,
    "current_value" DOUBLE PRECISION NOT NULL,
    "status" VARCHAR(16) NOT NULL,
    "error" TEXT,
    "workflow_id" INT NOT NULL REFERENCES "workflow" ("id") ON DELETE CASCADE
);
COMMENT ON COLUMN "workflow_run"."status" IS 'PENDING: pending\nRUNNING: running\nCOMPLETED: completed\nFAILED: failed';
        CREATE TABLE IF NOT EXISTS "workflow_block_run" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL,
    "position" INT NOT NULL,
    "input_value" DOUBLE PRECISION,
    "output_value" DOUBLE PRECISION,
    "status" VARCHAR(16) NOT NULL,
    "error" TEXT,
    "operation" VARCHAR(16) NOT NULL,
    "parameter" DOUBLE PRECISION NOT NULL,
    "block_id" INT REFERENCES "block" ("id") ON DELETE SET NULL,
    "run_id" INT NOT NULL REFERENCES "workflow_run" ("id") ON DELETE CASCADE,
    CONSTRAINT "uid_workflow_bl_run_id_359d4a" UNIQUE ("run_id", "position")
);
COMMENT ON COLUMN "workflow_block_run"."status" IS 'PENDING: pending\nRUNNING: running\nCOMPLETED: completed\nFAILED: failed';
COMMENT ON COLUMN "workflow_block_run"."operation" IS 'ADD: add\nSUB: sub\nMUL: mul\nDIV: div\nPOW: pow\nROOT: root\nROUND: round';"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        DROP TABLE IF EXISTS "workflow";
        DROP TABLE IF EXISTS "workflow_step";
        DROP TABLE IF EXISTS "workflow_block_run";
        DROP TABLE IF EXISTS "workflow_run";
        DROP TABLE IF EXISTS "block";"""


MODELS_STATE = (
    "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"
    "8W7PfwAdHjf9JnisM="
)
