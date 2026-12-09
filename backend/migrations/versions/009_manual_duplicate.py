"""Allow an explicit audited duplicate decision, preserving every historical row."""
from alembic import op

revision = "009_manual_duplicate"
down_revision = "008_graph_rotation"
branch_labels = None
depends_on = None


def upgrade():
    if op.get_bind().dialect.name not in {"mysql", "mariadb"}:
        raise RuntimeError("Manual duplicate migration requires the target MariaDB runtime")
    # One ALTER avoids a window with no decision constraint. No finding or effect is rewritten.
    op.execute("ALTER TABLE processing_corrections "
               "DROP CONSTRAINT processing_correction_decision, "
               "ADD CONSTRAINT processing_correction_decision "
               "CHECK (decision IN ('PDF','Zahlungsavis','Mahnung','ignored','duplicate'))")


def downgrade():
    raise RuntimeError("Audited decisions are persistent; restore the verified full backup for rollback")
