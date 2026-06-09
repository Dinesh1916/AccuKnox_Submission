"""
Q3 – Do Django signals run in the same database transaction as the caller?

PROOF:
1. Open transaction.atomic().
2. Save a MyModel row.
3. Inside the post_save handler:
     a. Count the row – it IS visible (count=1) because we share the txn.
     b. Mark the transaction for rollback via connection.set_rollback(True).
4. The atomic block exits → Django sees rollback flag → rolls back everything.
5. After the block, count rows in a fresh query → 0.

count_inside=1, count_after=0  →  signals run in the SAME transaction.
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from signals_demo.models import MyModel
import signals_demo.signals as sig


class Command(BaseCommand):
    help = "Q3: Prove Django signals run in the same DB transaction as the caller"

    def handle(self, *args, **options):
        self.stdout.write("\n=== Q3: Database Transaction ===\n")

        MyModel.objects.all().delete()
        sig.Q3_log.clear()
        sig.ACTIVE_QUESTION = "Q3"

        try:
            with transaction.atomic():
                obj = MyModel(name="q3_test")
                obj.save()          # fires handler; handler marks rollback
        except Exception as e:
            # TransactionManagementError is expected when set_rollback(True)
            # is used inside atomic() – Django raises it on block exit.
            self.stdout.write(f"(Expected exception on atomic exit: {type(e).__name__}: {e})\n")

        sig.ACTIVE_QUESTION = None

        count_after = MyModel.objects.filter(name="q3_test").count()

        self.stdout.write(
            f"Rows visible INSIDE handler (same txn) : {sig.Q3_log.get('count_inside_handler', 'N/A')}\n"
            f"Transaction rolled back by handler     : {sig.Q3_log.get('rolled_back', False)}\n"
            f"Rows in DB AFTER the atomic block      : {count_after}\n"
        )

        if count_after == 0 and sig.Q3_log.get("count_inside_handler") == 1:
            self.stdout.write(self.style.SUCCESS(
                "✔  CONCLUSION: Signals run in the SAME database transaction.\n"
                "   Handler saw the row (count=1 inside txn), rolled it back,\n"
                "   and it is gone (count=0) after the block exits.\n"
            ))
        else:
            self.stdout.write(self.style.WARNING(
                f"Unexpected – Q3_log={sig.Q3_log}, count_after={count_after}"
            ))
