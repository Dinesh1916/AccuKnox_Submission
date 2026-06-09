"""
Q2 – Do Django signals run in the same thread as the caller?

PROOF: Compare threading.get_ident() in the caller vs inside the handler.
Same ID → same thread.
"""
import threading
from django.core.management.base import BaseCommand
from signals_demo.models import MyModel
import signals_demo.signals as sig


class Command(BaseCommand):
    help = "Q2: Prove Django signals run in the same thread as the caller"

    def handle(self, *args, **options):
        self.stdout.write("\n=== Q2: Thread Identity ===\n")
        sig.Q2_log.clear()
        sig.ACTIVE_QUESTION = "Q2"

        caller_thread = threading.get_ident()
        self.stdout.write(f"Caller thread id  : {caller_thread}")

        obj = MyModel(name="q2_test")
        obj.save()

        sig.ACTIVE_QUESTION = None
        handler_thread = sig.Q2_log.get("handler_thread")
        self.stdout.write(f"Handler thread id : {handler_thread}\n")

        if caller_thread == handler_thread:
            self.stdout.write(self.style.SUCCESS(
                "✔  CONCLUSION: Signals run in the SAME thread as the caller.\n"
                "   Both thread IDs are identical.\n"
            ))
        else:
            self.stdout.write(self.style.ERROR(
                f"✘  Thread IDs differ: caller={caller_thread}, handler={handler_thread}"
            ))
